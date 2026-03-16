import json
import logging
import os
from datetime import datetime, timezone
from flask import Flask, request, jsonify, Response
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from sqlalchemy import text
import redis
import plivo

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

PLIVO_AUTH_ID    = os.getenv("PLIVO_AUTH_ID")
PLIVO_AUTH_TOKEN = os.getenv("PLIVO_AUTH_TOKEN")
PLIVO_NUMBER     = os.getenv("PLIVO_NUMBER")
BASE_URL         = os.getenv("BASE_URL")  # e.g. https://xxxx.ngrok-free.dev

app = Flask(__name__)
_db_url = os.getenv("POSTGRES_URL") or "postgresql://intern-abhay@localhost/calldb"
app.config["SQLALCHEMY_DATABASE_URI"] = _db_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

_redis_url = os.getenv("KV_URL") or "redis://localhost:6379"
rdb = redis.from_url(_redis_url, decode_responses=True)
SESSION_TTL = 30 * 60  # 30 minutes


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

class CallLog(db.Model):
    __tablename__ = "call_logs"

    id            = db.Column(db.Integer, primary_key=True)
    caller_number = db.Column(db.String(20), nullable=False)
    called_number = db.Column(db.String(20), nullable=False)
    call_status   = db.Column(db.String(50), nullable=False)
    plivo_call_uuid = db.Column(db.String(100), nullable=True)
    created_at    = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id":               self.id,
            "caller_number":    self.caller_number,
            "called_number":    self.called_number,
            "call_status":      self.call_status,
            "plivo_call_uuid":  self.plivo_call_uuid,
            "created_at":       self.created_at.isoformat(),
        }


# Create tables on startup (idempotent — safe on every cold start)
with app.app_context():
    db.create_all()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def xml_response(xml_string: str) -> Response:
    return Response(xml_string, mimetype="application/xml")


def _get_caller(req) -> str:
    """Extract caller number from Plivo POST params (form or JSON)."""
    return req.form.get("From") or req.args.get("From") or "unknown"


def _get_call_uuid(req) -> str:
    return req.form.get("CallUUID") or req.args.get("CallUUID") or ""


def _redis_safe_get(key: str):
    """Return parsed JSON from Redis, or None on any error."""
    try:
        raw = rdb.get(key)
        return json.loads(raw) if raw else None
    except redis.RedisError as e:
        logger.error("Redis error on GET %s: %s", key, e)
        return None


def _redis_safe_set(key: str, ttl: int, data: dict):
    try:
        rdb.setex(key, ttl, json.dumps(data))
    except redis.RedisError as e:
        logger.error("Redis error on SET %s: %s", key, e)


# ---------------------------------------------------------------------------
# IVR routes
# ---------------------------------------------------------------------------

@app.route("/api/answer", methods=["GET", "POST"])
def answer():
    """Plivo calls this when someone dials in."""
    try:
        caller    = _get_caller(request)
        call_uuid = _get_call_uuid(request)
        called    = request.form.get("To") or request.args.get("To") or PLIVO_NUMBER

        # 1. Store session in Redis
        session_data = {
            "caller_number": caller,
            "called_number": called,
            "call_uuid":     call_uuid,
            "step":          "main_menu",
            "started_at":    datetime.now(timezone.utc).isoformat(),
        }
        _redis_safe_set(f"call:{call_uuid}", SESSION_TTL, session_data)
        logger.info("Call started — UUID: %s  From: %s", call_uuid, caller)

        # 2. Log call start in PostgreSQL
        try:
            entry = CallLog(
                caller_number=caller,
                called_number=called,
                call_status="in_progress",
                plivo_call_uuid=call_uuid,
            )
            db.session.add(entry)
            db.session.commit()
        except Exception as e:
            logger.error("DB error logging call start: %s", e)
            db.session.rollback()

        # 3. Return welcome XML
        response = plivo.plivoxml.ResponseElement()
        get_digits = plivo.plivoxml.GetDigitsElement(
            action=f"{BASE_URL}/api/handle-input?call_uuid={call_uuid}",
            method="POST",
            timeout=10,
            num_digits=1,
            retries=3,
        )
        get_digits.add(plivo.plivoxml.SpeakElement(
            "Welcome to Acme Corp. "
            "Press 1 for Sales. "
            "Press 2 for Support. "
            "Press 3 to hear your caller ID."
        ))
        response.add(get_digits)
        response.add(plivo.plivoxml.SpeakElement("We did not receive your input. Goodbye."))
        return xml_response(response.to_string())
    except Exception as e:
        logger.error("Unhandled error in /api/answer: %s", e, exc_info=True)
        fallback = plivo.plivoxml.ResponseElement()
        fallback.add(plivo.plivoxml.SpeakElement("Sorry, a system error occurred. Please try again later."))
        return xml_response(fallback.to_string())


@app.route("/api/handle-input", methods=["GET", "POST"])
def handle_input():
    """Plivo posts the digit pressed here."""
    try:
        digit     = request.form.get("Digits") or request.args.get("Digits") or \
                    request.form.get("Digit") or request.args.get("Digit") or ""
        call_uuid = request.form.get("CallUUID") or request.args.get("call_uuid") or \
                    request.args.get("CallUUID") or ""
        caller    = _get_caller(request)

        logger.info("Digit: %s  UUID: %s  Caller: %s", digit, call_uuid, caller)

        # Update Redis session
        session_key  = f"call:{call_uuid}"
        session_data = _redis_safe_get(session_key) or {}

        response = plivo.plivoxml.ResponseElement()

        if digit == "1":
            session_data["step"] = "routed_sales"
            _redis_safe_set(session_key, SESSION_TTL, session_data)
            _update_call_status(call_uuid, "routed_sales")
            response.add(plivo.plivoxml.SpeakElement("Connecting you to Sales. Goodbye."))

        elif digit == "2":
            session_data["step"] = "routed_support"
            _redis_safe_set(session_key, SESSION_TTL, session_data)
            _update_call_status(call_uuid, "routed_support")
            response.add(plivo.plivoxml.SpeakElement("Connecting you to Support. Goodbye."))

        elif digit == "3":
            caller_from_session = session_data.get("caller_number") or caller
            spoken = " ".join(list(caller_from_session.replace("+", "plus ").replace("-", " ")))
            session_data["step"] = "read_caller_id"
            _redis_safe_set(session_key, SESSION_TTL, session_data)
            response.add(plivo.plivoxml.SpeakElement(f"Your caller ID is: {spoken}. Goodbye."))

        else:
            session_data["step"] = "invalid_input"
            _redis_safe_set(session_key, SESSION_TTL, session_data)
            logger.warning("Invalid digit '%s' from caller %s (UUID: %s)", digit, caller, call_uuid)
            response.add(plivo.plivoxml.SpeakElement("Invalid option. Please try again."))
            response.add(plivo.plivoxml.RedirectElement(f"{BASE_URL}/api/answer", method="POST"))

        return xml_response(response.to_string())
    except Exception as e:
        logger.error("Unhandled error in /api/handle-input: %s", e, exc_info=True)
        fallback = plivo.plivoxml.ResponseElement()
        fallback.add(plivo.plivoxml.SpeakElement("Sorry, a system error occurred. Please try again later."))
        return xml_response(fallback.to_string())


def _update_call_status(call_uuid: str, status: str):
    """Update call_logs row by plivo_call_uuid."""
    try:
        entry = CallLog.query.filter_by(plivo_call_uuid=call_uuid).first()
        if entry:
            entry.call_status = status
            db.session.commit()
            logger.info("Updated call %s → %s", call_uuid, status)
        else:
            logger.warning("No DB entry found for call_uuid %s", call_uuid)
    except Exception as e:
        logger.error("DB error updating call status: %s", e)
        db.session.rollback()


# ---------------------------------------------------------------------------
# Call history API
# ---------------------------------------------------------------------------

@app.route("/api/call-history/<phone_number>", methods=["GET"])
def call_history(phone_number):
    logs = (
        CallLog.query
        .filter_by(caller_number=phone_number)
        .order_by(CallLog.created_at.desc())
        .all()
    )
    return jsonify([log.to_dict() for log in logs])


# ---------------------------------------------------------------------------
# Previously built routes (kept intact)
# ---------------------------------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health():
    status = {"redis": "ok", "postgres": "ok"}
    errors = []
    try:
        rdb.ping()
    except Exception as e:
        status["redis"] = "error"
        errors.append(f"redis: {e}")
    try:
        db.session.execute(text("SELECT 1"))
    except Exception as e:
        status["postgres"] = "error"
        errors.append(f"postgres: {e}")
    overall = "healthy" if all(v == "ok" for v in status.values()) else "unhealthy"
    payload = {"status": overall, **status, "timestamp": datetime.now(timezone.utc).isoformat()}
    if errors:
        payload["error"] = "; ".join(errors)
    return jsonify(payload)


@app.route("/webhook-test", methods=["POST"])
def webhook_test():
    data = request.get_json(silent=True) or request.form.to_dict() or request.data.decode()
    logger.info("Received webhook data: %s", data)
    return jsonify({"received": True})


@app.route("/log-call", methods=["POST"])
def log_call():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    entry = CallLog(
        caller_number=data.get("caller_number", ""),
        called_number=data.get("called_number", ""),
        call_status=data.get("call_status", "unknown"),
    )
    db.session.add(entry)
    db.session.commit()
    logger.info("Logged call: %s", entry.to_dict())
    return jsonify(entry.to_dict()), 201


@app.route("/call-logs", methods=["GET"])
def call_logs():
    logs = CallLog.query.order_by(CallLog.created_at.desc()).all()
    return jsonify([log.to_dict() for log in logs])


@app.route("/start-session/<caller_id>", methods=["POST"])
def start_session(caller_id):
    session_data = {
        "caller_id":  caller_id,
        "step":       "greeting",
        "started_at": datetime.now(timezone.utc).isoformat(),
    }
    key = f"session:{caller_id}"
    _redis_safe_set(key, SESSION_TTL, session_data)
    return jsonify({"key": key, "session": session_data, "ttl_seconds": SESSION_TTL})


@app.route("/get-session/<caller_id>", methods=["GET"])
def get_session(caller_id):
    key = f"session:{caller_id}"
    data = _redis_safe_get(key)
    if data is None:
        return jsonify({"error": "Session not found or expired"}), 404
    ttl = rdb.ttl(key)
    return jsonify({"session": data, "ttl_seconds": ttl})


@app.route("/update-session/<caller_id>/<step>", methods=["PATCH"])
def update_session(caller_id, step):
    key = f"session:{caller_id}"
    data = _redis_safe_get(key)
    if data is None:
        return jsonify({"error": "Session not found or expired"}), 404
    old_step    = data["step"]
    data["step"] = step
    ttl = rdb.ttl(key)
    _redis_safe_set(key, ttl, data)
    logger.info("Session %s updated: %s -> %s", caller_id, old_step, step)
    return jsonify({"session": data, "ttl_seconds": ttl})


# ---------------------------------------------------------------------------

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        logger.info("Tables ready.")
    app.run(port=5001, debug=True)
