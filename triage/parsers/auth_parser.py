import re
from datetime import datetime

FAILED = re.compile(
    r'(\w{3}\s+\d+\s[\d:]+).*Failed password for (?:invalid user )?(\S+) from ([\d.]+)'
)
SUCCESS = re.compile(
    r'(\w{3}\s+\d+\s[\d:]+).*Accepted (?:password|publickey) for (\S+) from ([\d.]+)'
)


def _event(m):
    ts = datetime.strptime(f"2026 {m.group(1)}", "%Y %b %d %H:%M:%S")
    return {"time": ts, "user": m.group(2), "ip": m.group(3)}


def parse_auth_log(path):
    """Failed logins only (kept so test_parser.py still works)."""
    return parse_auth_log_full(path)["failed"]


def parse_auth_log_full(path):
    failed, success, total = [], [], 0
    with open(path) as f:
        for line in f:
            total += 1
            m = FAILED.search(line)
            if m:
                failed.append(_event(m))
                continue
            s = SUCCESS.search(line)
            if s:
                success.append(_event(s))
    return {"total_lines": total, "failed": failed, "success": success}