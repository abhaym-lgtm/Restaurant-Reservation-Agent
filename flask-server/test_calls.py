import requests
import json

BASE = "http://localhost:5000"

fake_calls = [
    {"caller_number": "+1-415-555-0101", "called_number": "+1-650-555-0202", "call_status": "completed"},
    {"caller_number": "+1-415-555-0303", "called_number": "+1-800-555-0404", "call_status": "missed"},
    {"caller_number": "+1-212-555-0505", "called_number": "+1-415-555-0606", "call_status": "busy"},
    {"caller_number": "+1-650-555-0707", "called_number": "+1-212-555-0808", "call_status": "failed"},
    {"caller_number": "+1-303-555-0909", "called_number": "+1-650-555-1010", "call_status": "completed"},
]

print("=== Posting fake call data ===\n")
for call in fake_calls:
    r = requests.post(f"{BASE}/log-call", json=call)
    print(f"POST /log-call -> {r.status_code}: {r.json()}")

print("\n=== Fetching all call logs ===\n")
r = requests.get(f"{BASE}/call-logs")
logs = r.json()
print(json.dumps(logs, indent=2))
print(f"\nTotal logs in DB: {len(logs)}")
