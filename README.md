# SOC Triage Platform

A Django web app that parses authentication logs, detects brute force attacks, assigns severity, maps alerts to MITRE ATT&CK, and shows the results on a security dashboard.

Built as a Level 1 SOC analyst portfolio project.

![Dashboard](docs/auth-log-results/dashboard.png)

## Features
- Upload Linux SSH `auth.log` files or Windows login events exported to CSV (Event IDs 4624 and 4625)
- Brute force detection: 10 or more failed logins from one IP within 5 minutes
- Severity rating and MITRE ATT&CK mapping (T1110 - Brute Force)
- Dashboard with counts of normal logins, failed logins and alerts
- Charts: normal vs failed logins, and top attacker IPs
- Result message after every upload, including "no suspicious activity found" for clean logs

## Test results

### 1. Linux SSH log with a brute force attack
A log with 60 failed logins from one IP within about 2 minutes. The platform flags the IP as High severity and maps it to MITRE ATT&CK T1110.

| Upload | Dashboard | Alerts |
|---|---|---|
| ![Upload](docs/auth-log-results/upload.png) | ![Dashboard](docs/auth-log-results/dashboard.png) | ![Alerts](docs/auth-log-results/alerts.png) |

### 2. Real Windows login log (no attack)
Windows Security events (4624 and 4625) exported from a personal laptop: 26 normal logins and 7 failed logins. No IP crossed the brute force threshold, so the correct result is 0 alerts. This shows the detector does not raise false alarms on normal activity.

| Upload | Dashboard | Alerts |
|---|---|---|
| ![Upload](docs/windows-log-results/upload.png) | ![Dashboard](docs/windows-log-results/dashboard.png) | ![Alerts](docs/windows-log-results/alerts.png) |

## How it works
1. The analyst uploads a log file.
2. A parser extracts every failed and successful login (time, username, source IP).
3. The detector groups failures by IP and flags any IP that crosses the threshold.
4. Alerts and login counts are saved to the database and shown on the dashboard.

## Tech stack
Python, Django, SQLite, Chart.js, HTML/CSS

## Project structure
```
config/             Django settings and URLs
triage/
  parsers/          auth_parser.py (Linux), windows_parser.py (Windows CSV)
  detectors/        brute_force.py
  models.py         LogUpload and Alert models
  views.py          Upload, dashboard and alerts pages
  templates/        HTML pages
sample_logs/        Sample SSH log for testing
docs/               Screenshots of test results
```

## Run locally
```
git clone https://github.com/Kishorgi/soc-triage-platform.git
cd soc-triage-platform
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000 and upload `sample_logs/auth.log`.

## Roadmap
- [ ] Web attack detection (SQL injection, scanning)
- [ ] Failed-then-successful login detection
- [ ] IP reputation enrichment (AbuseIPDB, VirusTotal)
- [ ] Incident timeline
- [ ] PDF incident report export

## Author
Kishor AB | [LinkedIn](https://www.linkedin.com/in/kishorab)