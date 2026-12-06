# Breach Analysis: The Marriott / Starwood Data Breach (2014–2018)

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 9)<br>
**Date:** October 2024<br>
**Focus:** Real-world breach investigation, attacker tools and techniques, and impact analysis

## Problem
In one of the largest data breaches on record, attackers had undetected access to the Starwood guest reservation database for about four years, including two years after Marriott acquired Starwood in 2016. The task was to investigate how the attack happened, what was taken, what it cost, and how it could have been prevented.

## What I did
- Built a timeline from the first intrusion in 2014 through detection in September 2018, public disclosure in November 2018, and the UK ICO fine in 2020
- Identified the targeted systems: the guest reservation database, payment card processing, passport data, the SPG loyalty program, and corporate IT
- Analyzed why attackers wanted each type of data (identity theft, payment fraud, possible nation-state espionage)
- Documented the attack toolkit:
  - **Web shell** on an internal application server for the initial foothold
  - **Remote Access Trojans (RATs)** for persistent remote control
  - **Mimikatz** to harvest credentials from memory
  - **RAM-scraping malware** to capture payment card data while it was decrypted in memory
  - **An open-source VPN tool** for remote access to the network
- Assessed the impact: around 383 million guest records, recovery costs, reputational damage, and legal action including the £18.4 million GDPR fine from the UK ICO
- Reviewed Marriott's response (incident response, forensics, customer communication) and recommended controls

## Key lessons
- **Assess security during acquisitions.** Marriott inherited a network that was already compromised.
- **Detection speed matters.** Four years of dwell time let the attackers take a huge amount of data.
- **Encrypt everything sensitive.** Some passport numbers were stored without encryption.

## Recommended controls
Anomaly detection, data loss prevention (DLP), security information and event management (SIEM), and secure VPN access.

## Files
- [Full investigation report (PDF)](P9-Marriott-Starwood-Breach-Report.pdf)

> Based on public reporting and the UK ICO's findings about the breach.
