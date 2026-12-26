#!/usr/bin/env python3
"""Topic 12 Lab: IPv4 / CIDR Subnet Calculator (pure Python stdlib, offline)."""

from __future__ import annotations

import ipaddress
import sys
from typing import Dict


def calculate_subnet(cidr_str: str) -> Dict[str, object]:
    # Strict IPv4 CIDR parsing (host bits allowed via strict=False)
    net = ipaddress.IPv4Network(cidr_str.strip(), strict=False)
    prefix = net.prefixlen
    total = net.num_addresses
    if prefix <= 30:
        usable = total - 2
        first_host = str(net.network_address + 1)
        last_host = str(net.broadcast_address - 1)
    elif prefix == 31:
        usable = 2
        first_host = str(net.network_address)
        last_host = str(net.broadcast_address)
    else:
        usable = 1
        first_host = str(net.network_address)
        last_host = str(net.network_address)

    return {
        "cidr": str(net),
        "network_id": str(net.network_address),
        "netmask": str(net.netmask),
        "broadcast": str(net.broadcast_address),
        "first_host": first_host,
        "last_host": last_host,
        "total_addresses": total,
        "usable_hosts": usable,
        "is_private": net.is_private,
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python3 labs/subnet_calc.py <ipv4/prefix>", file=sys.stderr)
        print("Example: python3 labs/subnet_calc.py 192.168.10.45/26", file=sys.stderr)
        return 2
    try:
        res = calculate_subnet(args[0])
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"CIDR             : {res['cidr']}")
    print(f"Network ID       : {res['network_id']}")
    print(f"Subnet Mask      : {res['netmask']}")
    print(f"Broadcast        : {res['broadcast']}")
    print(f"Usable Range     : {res['first_host']} - {res['last_host']}")
    print(f"Total Addresses  : {res['total_addresses']}")
    print(f"Usable Hosts     : {res['usable_hosts']}")
    print(f"Private (RFC1918): {res['is_private']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
