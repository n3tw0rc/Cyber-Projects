# Digital Forensic Investigation: The Case of the Stolen Szechuan Sauce

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 10), team project with Gabrielle Guevara<br>
**Date:** October 2024<br>
**Case:** [DFIR Madness Case 001](https://dfirmadness.com/the-stolen-szechuan-sauce/)<br>
**Tools:** FTK Imager, Volatility 2.6 and 3, EZ Timeline Explorer, EZ Registry Explorer, FLOSS, Wireshark, VirusTotal

## Problem
A small company's domain controller and a Windows 10 desktop were compromised on 19 September 2020. Using disk images, memory dumps, autoruns data, and a packet capture, the task was to work out how the attacker got in, what malware was used, how they moved through the network, and what data was stolen.

## What I did
- Analyzed memory with Volatility (`imageinfo`, `netscan`, `psxview`, `malfind`, `pstree`) to find hidden and injected processes
- Exported registry hives with FTK Imager and examined them in Registry Explorer (OS version, time zone, services, Amcache, ComDlg32 MRU)
- Pulled obfuscated strings from dumped process memory with FLOSS
- Traced the attack in Wireshark: ping, RDP brute force, payload download, command-and-control traffic, lateral movement
- Checked hashes and IP addresses on VirusTotal and CleanTalk
- Rebuilt the attack timeline, correcting for a time-zone misconfiguration on the virtual machines

## Key findings
| Question | Finding |
|---|---|
| Initial entry | RDP brute force (Hydra) against the domain controller from `194.61.24.102` |
| Malware | `coreupdater.exe`, a Metasploit / Meterpreter payload confirmed by its VirusTotal hash |
| Defense evasion | Migrated into the legitimate `spoolsv.exe` process (code injection found with `malfind`) |
| Command and control | `203.78.103.109` over port 443 |
| Persistence | Installed as a Windows service **and** a registry autorun on both machines |
| Lateral movement | RDP from the domain controller to `DESKTOP-SDN1RPT` using the same admin credentials |
| Data stolen | `secret.zip` from the domain controller (02:31 UTC) and `loot.zip` from the desktop (02:48 UTC) |
| Anti-forensics | Timestomping of `Beth_Secret.txt` with Meterpreter |

## Recommendations (based on CISA advisory AA20-245A)
Restrict and monitor RDP, enforce MFA and strong passwords, use application allowlisting, deploy EDR and network IDS feeding a SIEM, segment the network, retire end-of-life servers, and keep tested offline backups.

## Files
- [Full forensic investigation report (PDF)](P10-Forensic-Investigation-Report.pdf): 38 pages with 39 annotated figures

> All evidence comes from the public DFIR Madness training case. No real organization or person was involved.
