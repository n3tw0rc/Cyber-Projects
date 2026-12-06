# Network Administration: Scanning and Segmenting a Virtual Network

**Type:** Lab project (Lighthouse Labs Cybersecurity Program, Project 1)

**Date:** August 2024

**Tools:** Nmap, Zenmap, Wireshark, Cisco Packet Tracer, VirtualBox

## Problem
A small virtual network of three machines (Kali Linux, Ubuntu Linux server, Windows 11) needed to be mapped and assessed: which devices are on the network, what services they expose, and how the network should be segmented to reduce risk.

## What I did
- Ran intense Nmap scans (`nmap -T4 -A -v`) from all three machines while capturing traffic in Wireshark
- Documented each host's IP address, MAC address, OS, and open ports
- Mapped findings to the OSI model (MAC → Layer 2, IP → Layer 3, ports → Layer 4)
- Verified results with ping and ping-only scans (`nmap -sn`)
- Built a topology diagram and designed a segmentation plan

## Key findings
| Host | Open ports | Risk |
|---|---|---|
| Windows 11 (10.0.2.6) | 80, 135, 139, 445 | Unencrypted HTTP; SMB/NetBIOS exposed |
| Linux server (10.0.2.15) | 3306 (MySQL) | Database reachable from workstations |
| Kali (10.0.2.8) | None | Low |

## Recommendations
- Move the Linux server into its own server VLAN
- Allow MySQL (3306) only from approved hosts
- Restrict SMB (445) and NetBIOS (139) on Windows to limit lateral movement
- Replace HTTP (80) with HTTPS (443)
- Put the scanning machine on a separate management VLAN

## Files
- [Full report (PDF)](LHL-P1%20report.pdf)
- Nmap scan output: [Linux VM](P1nmapscanlinuxvm.txt) · [Windows VM](p1nmapscanWINvm.xml) · [Kali VM (Zenmap)](P1ZenKalivm.xml)
- Wireshark captures: [Linux VM](P1LinuxVm.pcapng) · [Windows VM](P1wiresharkWINvm.pcapng) · [Kali VM](P1wiresharkkalivm-1.pcapng)
- Topology views: [Kali](P1kalitoplog.png) · [Windows](P1toplogyWINvm.png)

> All work was done in an isolated VirtualBox lab using private addresses (10.0.2.0/24).
