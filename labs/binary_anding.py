#!/usr/bin/env python3
"""Topic 11 & 12 Lab: IPv4 Binary Converter & Bitwise Network ANDing Calculator.

Pure Python stdlib — runs 100% offline.
"""

from __future__ import annotations

import ipaddress
import sys
from typing import Dict


def to_binary_octets(addr: ipaddress.IPv4Address) -> str:
    return ".".join(f"{b:08b}" for b in addr.packed)


def compute_anding(ip_str: str, mask_str: str) -> Dict[str, str]:
    ip = ipaddress.IPv4Address(ip_str.strip())
    mask = ipaddress.IPv4Address(mask_str.strip())
    # Validate contiguous netmask (rejects non-contiguous masks like 255.0.255.0)
    mask_int = int(mask)
    if mask_int != 0:
        inverted = (~mask_int) & 0xFFFFFFFF
        if (inverted + 1) & inverted != 0:
            raise ValueError(f"Non-contiguous subnet mask: {mask_str}")
    net = ipaddress.IPv4Address(int(ip) & mask_int)
    prefix = bin(mask_int).count("1")
    return {
        "ip": str(ip),
        "ip_binary": to_binary_octets(ip),
        "mask": str(mask),
        "mask_binary": to_binary_octets(mask),
        "network_id": str(net),
        "network_binary": to_binary_octets(net),
        "cidr": f"{net}/{prefix}",
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("Usage: python3 labs/binary_anding.py <ipv4> <subnet_mask>", file=sys.stderr)
        print("Example: python3 labs/binary_anding.py 192.168.10.45 255.255.255.0", file=sys.stderr)
        return 2
    try:
        res = compute_anding(args[0], args[1])
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"IP      : {res['ip']:<16s}  {res['ip_binary']}")
    print(f"Mask    : {res['mask']:<16s}  {res['mask_binary']}")
    print(f"AND (->): {res['network_id']:<16s}  {res['network_binary']}")
    print(f"CIDR    : {res['cidr']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
