from triage.parsers.auth_parser import parse_auth_log
from triage.detectors.brute_force import detect_brute_force

events = parse_auth_log("sample_logs/auth.log")
alerts = detect_brute_force(events)

print("Alerts found:", len(alerts))
for a in alerts:
    print(a)