"""Exercise the checker as a developer would run it, via stdin."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


CHECK = Path(__file__).resolve().parents[1] / "skills/launch-listing-prep/scripts/check.py"
DRAFT = {
    "name": "Week Plan",
    "url": "https://example.com/planner",
    "tagline": "Plan a week of meals",
    "description": "Choose recipes and make one shopping list for the week.",
    "category": "productivity",
}


class CheckTests(unittest.TestCase):
    def run_check(self, data, expected=0):
        if isinstance(data, dict):
            data = json.dumps(data).encode()
        result = subprocess.run([sys.executable, str(CHECK)], input=data, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertFalse(result.stdout if expected else result.stderr)
        return (result.stderr if expected else result.stdout).decode()

    def reject(self, field, value):
        message = self.run_check({**DRAFT, field: value}, 1)
        self.assertIn(field + ":", message)
        return message

    def test_success_reports_only_counts_and_scope(self):
        output = self.run_check(DRAFT)
        self.assertIn("name 9/60", output)
        self.assertIn("0 distinct", output)
        self.assertIn("review", output)
        self.assertIn("Nothing was submitted", output)
        for text in DRAFT.values():
            self.assertNotIn(text, output)

    def test_required_and_nonstring_fields(self):
        for field in DRAFT:
            with self.subTest(field=field):
                draft = DRAFT.copy()
                del draft[field]
                self.assertIn(field + ":", self.run_check(draft, 1))
                self.reject(field, None)
        self.reject("tools", ["Cursor"])
        self.reject("name", 4)
        self.reject("category", "Developer tools")
        self.run_check(dict(DRAFT, category="developer-tools"))

    def test_private_and_unknown_fields_do_not_leak(self):
        for field in ("maker", "email", "image", "secret-key"):
            with self.subTest(field=field):
                output = self.run_check({**DRAFT, field: "secret-value"}, 1)
                self.assertNotIn("secret", output)
                self.assertIn("Unexpected field", output)

    def test_invalid_json_and_duplicate_keys_do_not_leak(self):
        draft = json.dumps(DRAFT).encode()
        for data in (b"", b"[1]", b"secret", b"\xffsecret", draft + draft,
                     b'{"name":"secret",' + draft[1:]):
            with self.subTest(data=data):
                output = self.run_check(data, 1)
                self.assertNotIn("secret", output)
                self.assertIn("JSON", output)
        self.reject("name", "bad\ud800")

    def test_name_and_tagline_must_stay_on_one_line(self):
        for field in ("name", "tagline"):
            for newline in ("\r", "\n", "\r\n"):
                with self.subTest(field=field, newline=newline):
                    self.assertIn("single line", self.reject(field, "a" + newline + "bc"))

    def test_input_limit_accepts_64_kib_and_rejects_one_more_byte_without_echo(self):
        raw = json.dumps(dict(DRAFT, name="privateMarkeré"), ensure_ascii=False).encode()
        at_limit = raw.ljust(64 * 1024)
        self.run_check(at_limit)
        output = self.run_check(at_limit + b" ", 1)
        self.assertIn("64 KiB", output)
        self.assertNotIn("privateMarker", output)

    def test_minima_after_cleanup_and_preserved_paragraph_breaks(self):
        self.reject("name", " \x00A ")
        self.reject("tagline", "a\t  b")
        self.reject("description", "a" * 17 + "    \x01 b")
        self.run_check(dict(DRAFT, name="AB", tagline="abcd",
                            description="a" * 9 + "  \r\n\r\n  " + "b" * 9))

    def test_browser_counts_utf16_units_before_trimming(self):
        for field, limit in (("name", 60), ("tagline", 80), ("description", 1200),
                             ("tools", 240)):
            with self.subTest(field=field):
                text = "a" * 20 + "😀" + " " * (limit - 22)
                self.run_check({**DRAFT, field: text})
                self.reject(field, text + " ")

    def test_distinct_tools_and_name_limit(self):
        names = "A, B, C, D, E, Test  Tool, test tool, ,"
        self.assertIn("6 distinct", self.run_check(dict(DRAFT, tools=names)))
        self.reject("tools", names + "F")
        self.run_check(dict(DRAFT, tools="😀" * 32))
        self.reject("tools", "😀" * 33)
        self.reject("tools", "A;B")

    def test_https_and_public_hosts(self):
        for host in ("example.com:443", "8.8.8.8", "[2606:4700:4700::1111]"):
            self.run_check(dict(DRAFT, url="https://" + host + "/app"))
        for host in ("localhost", "app.localhost.", "app.lan", "app.LOCAL",
                     "app.internal", "app.home.arpa", "10.0.0.1", "127.1", "0x7f000001",
                     "169.254.169.254", "[::1]", "[::ffff:127.0.0.1]", "[fe80::1]",
                     "[fec0::1]", "0177.0.0.1", "224.0.0.1", "app..com", "-app.com", "bad_host.com", "app.123",
                     "example.com:8080", "example.com:abc", "[::1", "example.com\\local"):
            with self.subTest(host=host):
                self.reject("url", "https://" + host)

    def test_url_privacy_and_syntax(self):
        for url in ("http://example.com", "https:///missing", "https://example.com/ab cd",
                    "https://example.com/%GG", "https://privateMarker@example.com/",
                    "https://example.com/?privateMarker", "https://example.com/#privateMarker",
                    "https://example.com/?", "https://example.com/#"):
            with self.subTest(url=url):
                self.assertNotIn("privateMarker", self.reject("url", url))

    def test_url_byte_limit_after_escaping(self):
        prefix = "https://example.com/"
        for suffix in ("", "é", "%C3%A9"):
            url = prefix + "a" * (512 - len(prefix) - (6 if suffix else 0)) + suffix
            self.run_check(dict(DRAFT, url=url))
            self.reject("url", url + "a")


if __name__ == "__main__":
    unittest.main()
