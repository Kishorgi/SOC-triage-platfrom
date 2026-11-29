from collections import defaultdict
from datetime import timedelta

def detect_brute_force(events, threshold=10, window_minutes=5):
    by_ip = defaultdict(list)
    for e in events:
        by_ip[e["ip"]].append(e["time"])

    alerts = []
    for ip, times in by_ip.items():
        times.sort()
        for i, start in enumerate(times):
            in_window = [t for t in times[i:] if t - start <= timedelta(minutes=window_minutes)]
            if len(in_window) >= threshold:
                alerts.append({
                    "ip": ip,
                    "count": len(in_window),
                    "first_seen": start,
                    "severity": "High",
                    "technique": "T1110 - Brute Force",
                })
                break
    return alerts