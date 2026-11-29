import csv
from datetime import datetime


def parse_windows_csv(path):
    failed, success, total = [], [], 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            total += 1
            try:
                ts = datetime.strptime(row["Time"], "%Y-%m-%d %H:%M:%S")
            except (KeyError, ValueError):
                continue
            user = (row.get("User") or "").strip()
            ip = (row.get("IP") or "").strip()
            if ip in ("", "-", "::1"):
                ip = "127.0.0.1"  # local login on this machine
            event = {"time": ts, "user": user, "ip": ip}

            if row.get("EventID") == "4625":
                failed.append(event)
            elif row.get("EventID") == "4624":
                # count only real user logons, not background service logons
                if row.get("LogonType") in ("2", "7", "10", "11") and not user.endswith("$"):
                    success.append(event)
    return {"total_lines": total, "failed": failed, "success": success}