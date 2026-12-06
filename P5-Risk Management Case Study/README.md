# Risk Management Plan: DHA Enterprise Inc. (ISO 27001)

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 5)<br>
**Date:** September 2024<br>
**Frameworks:** ISO 27001 risk management, NIST SP 800-53 Rev. 5 controls (SP 800-53B baselines), MITRE ATT&CK

## Problem
DHA Enterprise Inc. (DHAEI), an Ontario software and internet services company, was opening new branch offices in Brampton and Mississauga. The new technical, security, and user requirements introduced risks that needed to be identified, scored, and treated before rollout.

## What I did
- Defined the plan's purpose, scope, and users, including an asset inventory (servers, workstations, network equipment, software, data, and people)
- Created a risk scoring method: **Risk score = C (0–10) + I (0–10) + A (0–10) + Likelihood (0–5)**, out of 35, with six levels from Very Low to Very High
- Reviewed the branch-office requirements and identified the three biggest risks
- Assigned risk owners across three tiers (executives, IT managers, technicians)
- Mapped each risk to a MITRE ATT&CK tactic and selected NIST SP 800-53 controls to treat it
- Produced a Statement of Applicability (SoA) listing the 12 selected controls

## Key findings
| Risk | C | I | A | Likelihood | Score | Level | MITRE ATT&CK |
|---|---|---|---|---|---|---|---|
| Unauthorized infrastructure access (central monitoring server compromised) | 9 | 10 | 6 | 5 | 30 | High | TA0042 Resource Development |
| Network outage (users lose access to mapped drives) | 9 | 2 | 9 | 4 | 24 | Moderate | TA0040 Impact |
| Data breach (cached credentials or sensitive data on the RODC) | 8 | 7 | 2 | 4 | 21 | Moderate | TA0006 Credential Access |

## Risk treatment (NIST SP 800-53 controls)
- **Unauthorized infrastructure access:** PM-8 Critical Infrastructure Plan, RA-5 Vulnerability Monitoring, RA-10 Threat Hunting, SA-8 Security Engineering Principles, SC-7 Boundary Protection, SC-17 PKI Certificates
- **Network outage:** AC-6 Least Privilege, AC-6(3) Network Access to Privileged Commands, CM-7 Least Functionality, SI-14(3) Non-Persistent Connectivity
- **Data breach:** IA-5 Authenticator Management, AC-4 Information Flow Enforcement

## Files
- [Full risk management plan (PDF)](P5-Risk-Management-Plan-DHAEI.pdf)

> DHA Enterprise Inc. and all employee names in the plan are fictional, from the course scenario.
