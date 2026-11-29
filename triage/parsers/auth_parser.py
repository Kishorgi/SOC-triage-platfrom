import re
from datetime import datetime

FAILED = re.compile(
    r'(\w{3}\s+\d+\s[\d:]+).*Failed password for (?:invalid user )?(\S+) from ([\d.]+)'
)

def parse_auth_log(path):
    events = []
    with open(path) as f:
        for line in f:
            m = FAILED.search(line)
            if m:
                ts = datetime.strptime(f"2026 {m.group(1)}", "%Y %b %d %H:%M:%S")
                events.append({"time": ts, "user": m.group(2), "ip": m.group(3)})
    return events