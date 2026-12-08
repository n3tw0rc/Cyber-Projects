# Capstone: Premium House Lights Breach, Incident Response, and Training

**Type:** Capstone project (Lighthouse Labs Cybersecurity Program, Project 12)<br>
**Date:** October–November 2024<br>
**Frameworks:** NIST SP 800-61 incident response, MITRE ATT&CK, Cyber Kill Chain, NIST and ISO 27001:2022; PIPEDA, PCI DSS, and GDPR for compliance<br>
**Tools:** Wireshark, log analysis, `certutil` (SHA-256 evidence hashing)

## Problem
Premium House Lights Inc. (PHL), an Ontario luxury-lighting retailer with an e-commerce site, was breached on 19 February 2022. An attacker took the customer database and demanded a ransom. The capstone was a full response: investigate the breach, write the incident report, recommend security policies to management, and train employees.

## What I did
**1. Investigation and incident response report**
- Verified the integrity of all evidence files with SHA-256 hashes before analysis
- Reconstructed the attack from web server logs, database logs, and packet captures
- Mapped each step to MITRE ATT&CK techniques and the Cyber Kill Chain
- Recommended containment, eradication, and recovery steps, plus legal and notification duties under PIPEDA, PCI DSS, and GDPR

**2. Security policy email to management**: a short, prioritized set of recommendations (encryption, MFA, segmentation, patching, IR planning, training, SIEM monitoring)

**3. Employee awareness training presentation**: explained the breach through the Cyber Kill Chain and showed how training could have stopped it at each stage

## How the attack happened
| Stage | What the attacker did | MITRE ATT&CK (from report) |
|---|---|---|
| Reconnaissance | Crawled the website with Sitecheckerbot and probed for directories until finding `/uploads` | T1594, T1595 |
| Delivery and exploitation | Uploaded `shell.php` (a Python reverse shell to port 4444) to the unrestricted `/uploads` folder | T1505, T1059.003 |
| Discovery | As `www-data`, ran `ifconfig` and `nmap` against 10.10.1.0/24 and found the database server with SSH and Telnet open | |
| Lateral movement and credential access | Brute-forced Telnet on the database server and logged in with a weak password | T1021, T1110.001 |
| Privilege escalation | Abused `sudo` rights on `mysql` and `mysqldump` to dump the customer database | T1068, T1078 |
| Exfiltration | Copied the database to an external server with `scp`, then deleted the local copy | T1048 |
| Impact | Sent an extortion demand | |

## Key recommendations
- Restrict and validate file uploads; add a web application firewall
- Segment the web server from the database server; close Telnet; use firewall rules and ACLs
- Enforce strong passwords, MFA, and least-privilege `sudo` rules
- Encrypt customer data at rest and in transit
- Monitor with a SIEM; run regular vulnerability scans and IR drills
- Create a data breach response and notification plan

## Files
- [Incident response report (PDF)](P12-PHL-Incident-Response-Report.pdf)
- [Security policy email to management (PDF)](P12-Security-Policy-Email-to-Manager.pdf)
- [Employee training presentation (PDF)](P12-PHL-Employee-Training-Presentation.pdf)

> Premium House Lights Inc. is the fictional company in the Lighthouse Labs capstone scenario.
