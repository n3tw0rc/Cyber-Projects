# Log Monitoring Workflow: Detecting Suspicious Activity in Apache Logs

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 3)<br>
**Date:** September 2024<br>
**Tools:** Python (re, collections, smtplib), Bash, grep, Linux, VS Code

## Problem
"Turn a New Leaf", a non-profit youth employment agency, needed an automated way to monitor its Apache web server logs and alert a manager by email when suspicious activity, such as repeated failed logins, crossed a threshold.

## What I did
- Wrote a Python script ([`P3log.py`](scripts/P3log.py)) that counts HTTP 404 and 500 errors and ranks the source IP addresses by number of requests
- Used `grep` on a Linux server to pull out the most active IP, all 404 errors, and login-related requests into separate files for review
- Wrote a second Python script ([`EmailalertP3.py`](scripts/EmailalertP3.py)) that counts 401/403 responses and sends an email alert through SMTP (TLS) when the count exceeds a threshold of 10
- Stored the filtered results on shared storage as a backup

## Key findings
| Finding | Detail |
|---|---|
| 404 errors | 571 |
| 500 errors | 0 |
| Most active IP | `213.171.211.253` with 37 requests, probing WordPress paths such as `/wp-includes/wlwmanifest.xml` and `/xmlrpc.php` |
| Login-page requests | Repeated requests to `/wp-login.php` and `/administrator/` from multiple IPs |

The pattern of one IP rapidly requesting many WordPress paths points to automated scanning and possible brute-force preparation (MITRE ATT&CK [T1110](https://attack.mitre.org/techniques/T1110/)).

## Bash commands used
```bash
grep '213.171.211.253' New_leaf.txt > targetip.txt     # isolate the most active IP
grep '404' New_leaf.txt > 404_error.txt                # all 404 errors
grep 'login' New_leaf.txt > failedlogins.txt           # login-related requests
```

## Limitations and next steps
- `grep 'login'` finds requests to login pages, not confirmed failed logins. Many were 404s from bots probing for login pages that don't exist on this server.
- `grep '404'` and the `401|403` pattern match those digits anywhere in a line (for example in a byte count). Matching only the status-code field would make the counts more precise.
- Next steps: schedule the scripts with `cron`, match status codes by field, and add time-window detection (e.g. more than 10 failures from one IP within 5 minutes).

## How to run
```bash
cd scripts
python3 P3log.py
python3 EmailalertP3.py   # set the sender email and an app password first; never commit real credentials
```

## Files
- [Full report (PDF)](P3-Log-Monitoring-Workflow-report.pdf)
- [`scripts/`](scripts/): Python scripts
- [`logs/`](logs/): the sample Apache access log and the filtered output files

> The log file is a public sample Apache access log from December 2020 used for training. "Turn a New Leaf" is a fictional company from the course scenario.
