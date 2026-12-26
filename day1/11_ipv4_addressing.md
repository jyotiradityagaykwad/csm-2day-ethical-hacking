# Topic 11 — IPv4 Addressing & Binary Basics

## Key Concepts
- 32-bit address written as 4 octets (`0–255`)
- **Numeric-to-Binary conversion** (`128 64 32 16 8 4 2 1` place values)
- Private RFC 1918 ranges:
  - `10.0.0.0/8`
  - `172.16.0.0/12`
  - `192.168.0.0/16`
- Loopback (`127.0.0.1`) and Link-Local (`169.254.0.0/16`)

## Hands-On Lab (Run Offline!)
```bash
python3 labs/binary_anding.py 192.168.10.45 255.255.255.0
```
Paste your binary conversion & network ID below:
- IP Binary: `...`
- Mask Binary: `...`
- Network ID (AND result): `...`

## Commit Checkpoint
```bash
git add day1/11_ipv4_addressing.md
git commit -m "notes: complete topic 11 ipv4 addressing and binary"
```
