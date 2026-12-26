"""Unit and edge-case tests for the 3 offline Python workshop labs."""

from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from labs.binary_anding import compute_anding, main as anding_main
from labs.hash_checker import main as hash_main, sha256_regular_file, verify_sha256
from labs.subnet_calc import calculate_subnet, main as subnet_main


class TestWorkshopLabs(unittest.TestCase):
    def test_binary_anding_and_non_contiguous_mask_rejection(self) -> None:
        res = compute_anding("192.168.10.45", "255.255.255.0")
        self.assertEqual(res["network_id"], "192.168.10.0")
        self.assertEqual(res["cidr"], "192.168.10.0/24")
        self.assertEqual(res["ip_binary"], "11000000.10101000.00001010.00101101")
        with self.assertRaises(ValueError):
            compute_anding("192.168.10.45", "255.0.255.0")
        self.assertEqual(anding_main(["192.168.10.45", "255.255.255.0"]), 0)
        self.assertEqual(anding_main(["bad-ip", "255.255.255.0"]), 1)

    def test_subnet_calc_edge_cases(self) -> None:
        s26 = calculate_subnet("192.168.10.45/26")
        self.assertEqual(s26["network_id"], "192.168.10.0")
        self.assertEqual(s26["broadcast"], "192.168.10.63")
        self.assertEqual(s26["usable_hosts"], 62)
        self.assertTrue(s26["is_private"])

        s31 = calculate_subnet("10.0.0.0/31")
        self.assertEqual(s31["usable_hosts"], 2)
        s32 = calculate_subnet("10.0.0.5/32")
        self.assertEqual(s32["usable_hosts"], 1)

        self.assertEqual(subnet_main(["192.168.10.45/24"]), 0)
        self.assertEqual(subnet_main(["192.168.10.45/33"]), 1)

    def test_hash_checker_integrity_and_validation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.txt"
            data = b"Cyber Shadow Matrix offline lab"
            p.write_bytes(data)
            expected = hashlib.sha256(data).hexdigest()

            self.assertEqual(sha256_regular_file(p), expected)
            self.assertTrue(verify_sha256(p, expected))
            self.assertTrue(verify_sha256(p, expected.upper()))
            self.assertEqual(hash_main([str(p), expected]), 0)

            # 1-bit tamper MUST fail with exit code 2
            p.write_bytes(b"Cyber Shadow Matrix offline lac")
            self.assertFalse(verify_sha256(p, expected))
            self.assertEqual(hash_main([str(p), expected]), 2)

            # Malformed expected hash rejected
            with self.assertRaises(ValueError):
                verify_sha256(p, "not-a-sha256")
            self.assertEqual(hash_main([str(p), "zz"]), 1)
            self.assertEqual(hash_main([str(Path(td) / "missing.txt")]), 1)


if __name__ == "__main__":
    unittest.main()
