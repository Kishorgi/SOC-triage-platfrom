import random
from datetime import datetime, timedelta

random.seed(1)
users = ["root", "admin", "ubuntu", "test", "oracle", "user"]
lines = []
t = datetime(2026, 11, 28, 10, 15, 0)

# Attacker: 60 failed logins in about 2 minutes
for _ in range(60):
    t += timedelta(seconds=random.randint(1, 3))
    u = random.choice(users)
    lines.append(f"{t.strftime('%b %d %H:%M:%S')} server sshd[1234]: Failed password for {u} from 192.168.1.50 port {random.randint(40000, 60000)} ssh2")

# Normal user: 2 typos and then a successful login
t += timedelta(minutes=30)
for _ in range(2):
    t += timedelta(seconds=20)
    lines.append(f"{t.strftime('%b %d %H:%M:%S')} server sshd[2001]: Failed password for kishor from 192.168.1.20 port 51000 ssh2")
t += timedelta(seconds=15)
lines.append(f"{t.strftime('%b %d %H:%M:%S')} server sshd[2001]: Accepted password for kishor from 192.168.1.20 port 51000 ssh2")

with open("sample_logs/auth.log", "w") as f:
    f.write("\n".join(lines) + "\n")
print("Created sample_logs/auth.log with", len(lines), "lines")