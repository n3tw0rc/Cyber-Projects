# Phishing Incident Response Playbook: Box Manufacturing Inc.

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 4)<br>
**Date:** September 2024<br>
**Frameworks:** NIST SP 800-61 Rev. 2 (Computer Security Incident Handling Guide), SANS Incident Handler's Handbook

## Problem
Box Manufacturing Inc., a small business, had no formal plan for responding to cyber incidents. As the external MSSP security specialist, the task was to write an incident response playbook for one of the most common attacks: phishing.

## What I did
- Wrote a complete phishing incident response plan with purpose, scope, authority, and key definitions
- Defined the Cyber Security Incident Response Team (CSIRT): roles, responsibilities, contacts, and escalation paths
- Documented the full incident lifecycle: Prepare → Identify → Contain → Eradicate → Recover → Lessons Learned
- Set escalation rules, such as reporting unresolved critical incidents to the CEO after 48 hours
- Wrote two communication templates: a technical incident report for the MSSP consultant and a plain-language update for the CEO
- Added governance sections: revision history, annual testing and review cycle, and approvals

## Key elements of the playbook
| Phase | Example actions |
|---|---|
| Prepare | Build the CSIRT, run mock drills, set Maximum Tolerable Downtime and Acceptable Interruption Window |
| Identify | Look for unusual remote access, malware, and compromised credentials; triage and gather evidence |
| Contain | Communication plan, status updates to leadership, stop further damage |
| Eradicate | Remove all traces of malware; rebuild compromised machines before reconnecting them |
| Recover | Restore from trusted backups; add monitoring for repeat activity |
| Lessons learned | Post-incident review and process improvements |

## Recommendations
- Use an internal email system and restrict external email where possible
- Train employees with current phishing examples and tactics
- Extend the playbook with response workflows for other threat types

## Files
- [Full playbook (PDF)](P4-Phishing-IR-Playbook.pdf)

> "Box Manufacturing Inc." and all names and contacts in the playbook are fictional, from the course scenario.
