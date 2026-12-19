#!/usr/bin/env python3
"""Unit tests for .github/scripts/update_formula.py."""

from __future__ import annotations

import unittest

from update_formula import (
    normalize_version,
    parse_sha256sums,
    release_tarball_name,
    render_formula,
)


class UpdateFormulaTests(unittest.TestCase):
    def test_normalize_version(self) -> None:
        self.assertEqual(normalize_version("0.3.0"), "0.3.0")
        self.assertEqual(normalize_version("v0.3.0"), "0.3.0")
        self.assertEqual(normalize_version("1.2.3-rc.1"), "1.2.3-rc.1")
        with self.assertRaises(ValueError):
            normalize_version("not-a-version")

    def test_parse_sha256sums(self) -> None:
        digest = "a" * 64
        body = f"{digest}  {release_tarball_name('0.3.0')}\n"
        self.assertEqual(parse_sha256sums(body, "trajprune-v0.3.0.tar.gz"), digest)
        with self.assertRaises(ValueError):
            parse_sha256sums(body, "other.tar.gz")

    def test_render_formula_contains_expected_stanzas(self) -> None:
        digest = "b" * 64
        rb = render_formula("0.3.0", digest)
        self.assertIn('class Trajprune < Formula', rb)
        self.assertIn(
            'url "https://github.com/rshu/TrajPrune/releases/download/v0.3.0/trajprune-v0.3.0.tar.gz"',
            rb,
        )
        self.assertIn(f'sha256 "{digest}"', rb)
        self.assertIn('depends_on "node"', rb)
        self.assertNotIn("revision ", rb)

        rb_rev = render_formula("0.3.0", digest, revision=2)
        self.assertIn("  revision 2\n", rb_rev)


if __name__ == "__main__":
    unittest.main()
