from triage.parsers.auth_parser import parse_auth_log

events = parse_auth_log("sample_logs/auth.log")
print("Total failed logins:", len(events))
for e in events[:10]:
    print(e)