#!/usr/bin/env python3
"""Topic 20 Lab: Safe SHA-256 File Integrity Checker (pure Python stdlib, offline)."""

from __future__ import annotations

import hashlib
import hmac
import os
import re
import stat
import sys
from pathlib import Path

CHUNK_SIZE = 1024 * 1024
MAX_FILE_BYTES = 2 * 1024 * 1024 * 1024  # 2 GiB safety cap
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
_REPARSE_ATTR = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)


def sha256_regular_file(path: Path) -> str:
    """Stream SHA-256 from a regular non-symlink file (safe on Linux & Windows)."""
    l_st = os.lstat(path)
    if stat.S_ISLNK(l_st.st_mode) or (getattr(l_st, "st_file_attributes", 0) & _REPARSE_ATTR):
        raise ValueError(f"Refusing symlink or reparse point: {path}")
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    fd = os.open(path, flags)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise ValueError(f"Path is not a regular file: {path}")
        if l_st.st_ino and st.st_ino and (l_st.st_dev, l_st.st_ino) != (st.st_dev, st.st_ino):
            raise ValueError(f"File swapped during open (TOCTOU): {path}")
        if st.st_size > MAX_FILE_BYTES:
            raise ValueError(f"File exceeds size cap ({MAX_FILE_BYTES:,} B)")
        h = hashlib.sha256()
        total = 0
        while True:
            chunk = os.read(fd, CHUNK_SIZE)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_FILE_BYTES:
                raise ValueError(f"File grew beyond size cap ({MAX_FILE_BYTES:,} B)")
            h.update(chunk)
        return h.hexdigest()
    finally:
        os.close(fd)


def verify_sha256(path: Path, expected_hex: str) -> bool:
    norm = expected_hex.strip().lower()
    if not _HEX64_RE.match(norm):
        raise ValueError("Expected SHA-256 must be exactly 64 hexadecimal characters.")
    actual = sha256_regular_file(path)
    return hmac.compare_digest(actual, norm)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) not in (1, 2):
        print("Usage: python3 labs/hash_checker.py <file> [expected_sha256]", file=sys.stderr)
        return 2
    target = Path(args[0])
    try:
        if len(args) == 1:
            safe_name = re.sub(r"[\x00-\x1f\x7f-\x9f]", "", target.name)
            print(f"{sha256_regular_file(target)}  {safe_name}")
            return 0
        ok = verify_sha256(target, args[1])
        print("MATCH: file integrity verified." if ok else "MISMATCH: file content differs from expected hash!")
        return 0 if ok else 2
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
