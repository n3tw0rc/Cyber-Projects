# Cat Scan II (Big Dog): Risk Assessment and Network Monitoring Design

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 2)<br>
**Date:** August 2024<br>
**Tools and frameworks:** Paessler PRTG Network Monitor, Nmap, NIST SP 800-60 security categorization, CVSS, MITRE ATT&CK, CVE/NVD

## Problem
Big Dog, a small business, needed its network assets prioritized by risk and a monitoring system designed to detect attacks across its Windows, Linux, and Kali systems. As the security manager ("Cat"), the task was to rank the assets, identify the vulnerabilities that matter most, and configure PRTG sensors with alert thresholds.

## What I did
- Categorized six asset classes (Privacy, Proprietary IP, Admin, Financial, Security Management, Systems) using the NIST security categorization method and the CIA triad
- Scanned the network to identify operating systems, versions, and open services
- Mapped likely threats to each asset using MITRE ATT&CK techniques and threat groups (e.g. T1557 Adversary-in-the-Middle, T1566.004 Spearphishing Voice, FIN8, Indrik Spider)
- Linked real CVEs to each OS, including CVE-2021-34527 (PrintNightmare), CVE-2022-25636 (Linux netfilter), and CVE-2024-3094 (XZ Utils backdoor)
- Designed 17 PRTG sensors, each with a description, associated IOCs, rationale, priority, and alert thresholds

## Key findings
| Asset class | Security impact level |
|---|---|
| Privacy (P) | High |
| Proprietary IP | High |
| Admin (A) | High |
| Financial (F) | High |
| Security Management (SM) | High |
| Systems (S) | Low |

- Event log and file-integrity sensors are the most important for detecting tampering (e.g. MITRE T1070.001, clearing Windows event logs)
- Bandwidth and ping sensors establish the network baseline that makes anomalies visible
- Outdated OS patches were a key risk across Windows, Linux, and Kali

## Recommendations
- Patch operating systems, applications, BIOS, and firmware regularly
- Encrypt data at rest and in transit
- Enforce MFA and strong passphrases
- Train employees on phishing and current threats
- Adopt zero trust and least privilege
- Maintain a backup and disaster recovery plan

## Files
- [Full report (PDF)](P2-Cat-Scan-II-Big-Dog-report.pdf): includes the complete 17-sensor table

> All scanning was done in an isolated VirtualBox lab. "Big Dog" is a fictional company from the course scenario.
