import sys, os, io
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from http.server import BaseHTTPRequestHandler
from app import app as flask_app


class handler(BaseHTTPRequestHandler):
    """WSGI-to-BaseHTTPRequestHandler adapter for Vercel Python runtime."""

    def do_GET(self):    self._handle()
    def do_POST(self):   self._handle()
    def do_PUT(self):    self._handle()
    def do_DELETE(self): self._handle()
    def do_PATCH(self):  self._handle()

    def _handle(self):
        content_length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(content_length)

        environ = {
            "REQUEST_METHOD":    self.command,
            "SCRIPT_NAME":       "",
            "PATH_INFO":         self.path.split("?")[0],
            "QUERY_STRING":      self.path.split("?", 1)[1] if "?" in self.path else "",
            "CONTENT_TYPE":      self.headers.get("Content-Type", ""),
            "CONTENT_LENGTH":    str(content_length),
            "SERVER_NAME":       "vercel",
            "SERVER_PORT":       "443",
            "SERVER_PROTOCOL":   self.request_version,
            "wsgi.version":      (1, 0),
            "wsgi.url_scheme":   "https",
            "wsgi.input":        io.BytesIO(body),
            "wsgi.errors":       sys.stderr,
            "wsgi.multithread":  False,
            "wsgi.multiprocess": False,
            "wsgi.run_once":     False,
        }
        for k, v in self.headers.items():
            environ["HTTP_" + k.upper().replace("-", "_")] = v

        resp = {}

        def start_response(status, headers, exc_info=None):
            resp["status"] = status
            resp["headers"] = headers

        chunks = list(flask_app(environ, start_response))

        self.send_response(int(resp["status"].split(" ", 1)[0]))
        for k, v in resp["headers"]:
            self.send_header(k, v)
        self.end_headers()
        for chunk in chunks:
            self.wfile.write(chunk)
