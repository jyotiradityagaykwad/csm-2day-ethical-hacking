# Cyber Shadow Matrix — 2-Day Ethical Hacking Workshop Portfolio

> **How to use this template:** Click **Use this template → Create a new repository** on GitHub, clone your own copy, complete each worksheet during class, run the 3 offline Python labs, and commit your progress!

- **Student Name:** `<Your Name>`
- **College / Branch / Year:** `<Your College — CS / IT / AI-DS / E&TC>`
- **Batch Date:** `<DD MMM YYYY>`
- **Trainer:** Mr. Jyotiraditya Gaykwad — Founder, Cyber Shadow Matrix (MSME `UDYAM-MH-14-0198649`)

> **Ethical & Legal Scope:** All topics, labs, and practice scripts in this repository are strictly for **authorized, local offline, or classroom VM environments only**. Never test systems, Wi-Fi networks, or devices without explicit written permission.

---

## Day 1 — Foundations, Linux and Networking (Topics 01–11)

- [ ] [`day1/01_data_and_you.md`](day1/01_data_and_you.md) — Data and You
- [ ] [`day1/02_cybercrime_and_cybersecurity.md`](day1/02_cybercrime_and_cybersecurity.md) — Cybercrime and Cybersecurity
- [ ] [`day1/03_examples_of_cybercrime.md`](day1/03_examples_of_cybercrime.md) — Examples of Cybercrime
- [ ] [`day1/04_types_of_hackers.md`](day1/04_types_of_hackers.md) — Types of Hackers
- [ ] [`day1/05_history_of_linux.md`](day1/05_history_of_linux.md) — History of Linux
- [ ] [`day1/06_virtualization.md`](day1/06_virtualization.md) — Virtualization
- [ ] [`day1/07_kali_linux_installation.md`](day1/07_kali_linux_installation.md) — Kali Linux Installation
- [ ] [`day1/08_linux_command_mastery.md`](day1/08_linux_command_mastery.md) — Linux Command Mastery
- [ ] [`day1/09_osint.md`](day1/09_osint.md) — Passive OSINT (Public-Source Research)
- [ ] [`day1/10_network_topologies.md`](day1/10_network_topologies.md) — Network Topologies
- [ ] [`day1/11_ipv4_addressing.md`](day1/11_ipv4_addressing.md) — IPv4 Addressing & Binary Basics

## Day 2 — Scanning, Security Testing and CTF (Topics 12–22)

- [ ] [`day2/12_subnetting_and_cidr.md`](day2/12_subnetting_and_cidr.md) — Subnetting, Network ANDing & CIDR
- [ ] [`day2/13_mac_addresses.md`](day2/13_mac_addresses.md) — MAC Addresses
- [ ] [`day2/14_tcp_vs_udp.md`](day2/14_tcp_vs_udp.md) — TCP vs UDP
- [ ] [`day2/15_common_ports.md`](day2/15_common_ports.md) — Common Ports Reference
- [ ] [`day2/16_dns_dhcp_and_http.md`](day2/16_dns_dhcp_and_http.md) — DNS, DHCP and HTTP
- [ ] [`day2/17_ipv6.md`](day2/17_ipv6.md) — IPv6
- [ ] [`day2/18_nmap_mastery.md`](day2/18_nmap_mastery.md) — Nmap Mastery (Local VM Only)
- [ ] [`day2/19_nmap_scanning_and_enumeration_lab.md`](day2/19_nmap_scanning_and_enumeration_lab.md) — Nmap Scanning & Enumeration (Lab)
- [ ] [`day2/20_system_security_testing_lab.md`](day2/20_system_security_testing_lab.md) — System Security Testing & PQC Check (Lab)
- [ ] [`day2/21_android_security_testing_lab.md`](day2/21_android_security_testing_lab.md) — Android Security & Image Lineage (Lab)
- [ ] [`day2/22_capture_the_flag_ctf.md`](day2/22_capture_the_flag_ctf.md) — Capture the Flag (CTF) Write-Up

---

## Offline Python Practice Labs (Stdlib Only — Zero Installs)

```bash
# 1. Decimal <-> Binary + IPv4 Bitwise Network ANDing (Topics 11 & 12)
python3 labs/binary_anding.py 192.168.10.45 255.255.255.0

# 2. IPv4 / CIDR Subnet Calculator (Topic 12)
python3 labs/subnet_calc.py 192.168.10.45/24

# 3. SHA-256 File Integrity Verifier (Topic 20)
python3 labs/hash_checker.py README.md

# 4. Run automated unit tests (same suite run by GitHub Actions!)
python3 -m unittest discover -s tests -v
```

---

## 5-Minute Git Cheat Sheet (For Beginners)

```bash
# Minute 1 setup (MUST match your verified GitHub email so commits appear on your graph!)
git config --global user.name "Your Full Name"
git config --global user.email "your-verified-github-email@example.com"

# Daily save & publish loop
git status
git add day1/01_data_and_you.md
git commit -m "notes: complete topic 01 data and you"
git push
```

> **Safety Rule:** Never commit passwords, API keys, private `.pem`/`.key` files, `.pcap` captures with real traffic, or screenshots containing personal phone numbers/OTPs/IDs.
