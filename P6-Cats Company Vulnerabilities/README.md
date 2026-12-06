# Vulnerability Assessment with OpenVAS: Cat's Company

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 6)<br>
**Date:** September 2024<br>
**Tools:** OpenVAS / Greenbone Vulnerability Management (GVM 23.11), Kali Linux, VirtualBox

## Problem
Cat's Company, a managed service provider, needed a vulnerability assessment of two endpoints, a Windows 11 machine and an Ubuntu Linux server, to find, prioritize, and fix security weaknesses.

## What I did
- Installed, updated, and verified OpenVAS/GVM on Kali Linux (`gvm-check-setup`, `greenbone-feed-sync`, `gvm-start`)
- Configured scans: ICMP, TCP-ACK and ARP alive tests; top 1000 TCP and UDP ports; Full and Fast scan; quality of detection of 70% or higher
- Re-ran the scans against the /24 subnet after the first single-IP scans returned incomplete results
- Analyzed and filtered the results per host, separated successful and unsuccessful checks, and ranked the top five findings
- Wrote up each finding with severity, impact, affected asset, compliance implications, mitigation, and rationale for priority

## Key findings
| Finding | Severity (CVSS) | Affected host |
|---|---|---|
| TCP Timestamps Information Disclosure | Low (2.6) | Windows 11, Ubuntu |
| ICMP Timestamp Reply Information Disclosure | Low (2.1) | Ubuntu |
| Database Open Access Information Disclosure (MySQL on 3306) | Log / informational | Ubuntu |
| Microsoft IIS Detection (HTTP) | Log / informational | Windows 11 |
| OS Detection Consolidation and Reporting | Log / informational | Windows 11 |

Both hosts had a small attack surface. The most actionable issues were information disclosure (uptime and time leaks) and a database reachable over the network.

## Recommendations
- Disable TCP timestamps: `net.ipv4.tcp_timestamps = 0` on Linux; `netsh int tcp set global timestamps=disabled` on Windows
- Block ICMP timestamp requests at the host firewall
- Restrict MySQL access to approved hosts, enforce authentication, and encrypt sensitive data
- Patch regularly and run vulnerability scans on a schedule

## Files
- [Full assessment report (PDF)](P6-Vulnerability-Assessment-report.pdf)
- [`openvas-reports/`](openvas-reports/): raw OpenVAS scan reports for each host
- [`scan-results/`](scan-results/): exported scan results (Excel)

> All scanning was done in an isolated VirtualBox lab on private addresses (10.0.2.0/24). "Cat's Company" is a fictional company from the course scenario.
