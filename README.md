# SOC Triage Platform

A Django web app that parses SSH authentication logs, detects brute force attacks, assigns severity, and maps alerts to MITRE ATT&CK.

Built as a Level 1 SOC analyst portfolio project.

## Features
- Upload and parse Linux SSH auth logs
- Brute force detection (10 or more failed logins from one IP within 5 minutes)
- Severity rating for each alert
- MITRE ATT&CK mapping (T1110 - Brute Force)
- Alert dashboard with a dark, 3D-style interface

## Screenshots

### Upload page
![Upload page](docs/upload.png)

### Detected alerts
![Alerts page](docs/alerts.png)

## How it works
1. The analyst uploads an `auth.log` file.
2. The parser extracts each failed login (time, username, source IP).
3. The detector groups failures by IP and flags any IP that crosses the threshold.
4. Alerts are saved to the database and shown on the dashboard.

## Tech stack
Python, Django, SQLite, HTML/CSS

## Project structure
```
config/             Django settings and URLs
triage/
  parsers/          Log parsers (auth_parser.py)
  detectors/        Detection rules (brute_force.py)
  models.py         LogUpload and Alert models
  views.py          Upload and alert pages
  templates/        HTML pages
sample_logs/        Sample logs for testing
docs/               Screenshots
```

## Run locally
```
git clone https://github.com/Kishorgi/soc-triage-platform.git
cd soc-triage-platform
python -m venv venv
venv\Scripts\activate
pip install django requests
python manage.py migrate
python manage.py runserver
```
Then open http://127.0.0.1:8000 and upload `sample_logs/auth.log`.

## Roadmap
- [ ] Web attack detection (SQL injection, scanning)
- [ ] Failed-then-successful login detection
- [ ] IP reputation enrichment (AbuseIPDB, VirusTotal)
- [ ] Incident timeline
- [ ] PDF incident report export
- [ ] Dashboard charts

## Author
Kishor AB | [LinkedIn](https://www.linkedin.com/in/kishorab)