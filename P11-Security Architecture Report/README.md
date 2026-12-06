# Security Architecture Assessment: E-Commerce Company

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 11)<br>
**Date:** October 2024<br>
**Frameworks:** NIST Cybersecurity Framework ("Protect" function), PCI DSS, GDPR

## Problem
An e-commerce company ran its website, payment gateway, and customer database on a flat network with little segmentation, outdated endpoint protection, and no monitoring. The task was to assess the current architecture and design a secure target state that supports compliance and future growth.

## What I did
- Reviewed the current network, servers, workstations, wireless network, and remote access
- Identified vulnerabilities and the business risks they create
- Set architecture goals from business requirements, compliance needs (PCI DSS, GDPR), and growth plans
- Recommended controls across seven areas: network, data, endpoint, identity and access management (IAM), cloud, incident response, and physical security
- Built a phased roadmap with resource requirements

## Key findings
| Area | Weakness |
|---|---|
| Web server | Hosts both the website and the payment gateway; weak access control and encryption |
| Database | Shares hardware with the public web server |
| Firewall | No deep packet inspection or intrusion prevention |
| Workstations | Outdated antivirus and weak access controls |
| Wireless | Weak authentication; not separated from internal systems |
| Patching | No structured patch process |
| Remote access | No VPN with MFA |
| Monitoring | No intrusion detection or real-time monitoring |

## Implementation roadmap
| Phase | Timeline | Actions |
|---|---|---|
| 1. Immediate | 0–3 months | Network segmentation, firewall upgrade with IDS/IPS, patch management, VPN with MFA |
| 2. Medium term | 3–6 months | Move the database to its own server, encrypt sensitive data at rest, update endpoint protection, role-based access control and MFA |
| 3. Long term | 6–12 months | SIEM for real-time monitoring, formal incident response plan, cloud security controls |

## Files
- [Full security architecture report (PDF)](P11-Security-Architecture-Report.pdf)

> The e-commerce company is a fictional scenario from the course.
