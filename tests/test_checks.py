import datetime as dt
import io
import unittest
import urllib.error
from unittest import mock

from scripts import check_links, discover, securitytxt

NOW = dt.datetime(2026, 12, 27, tzinfo=dt.timezone.utc)


class SecurityTxtTests(unittest.TestCase):
    def test_valid_file_with_byte_order_mark(self):
        parsed = securitytxt.parse("\ufeffContact: mailto:a@example.org\nExpires: 2027-06-01T00:00:00z\n")
        self.assertEqual(securitytxt.problems(parsed, NOW), [])
        self.assertFalse(securitytxt.expires_soon(parsed, now=NOW))

    def test_expired_and_missing_fields(self):
        self.assertEqual(securitytxt.problems(securitytxt.parse("Expires: 2026-12-25T00:00:00Z"), NOW),
                         ["no Contact", "expired 2026-12-25"])
        self.assertEqual(securitytxt.problems(securitytxt.parse("Contact: a@example.org"), NOW), ["no Expires"])

    def test_expires_soon_excludes_expired_files(self):
        for value, expected in (("2026-12-31", True), ("2026-12-25", False), ("2027-03-01", False)):
            with self.subTest(value=value):
                self.assertEqual(securitytxt.expires_soon(securitytxt.parse(f"Expires: {value}"), now=NOW), expected)


class LinkTests(unittest.TestCase):
    @staticmethod
    def http_error(code):
        return urllib.error.HTTPError("https://example.org", code, "", {}, io.BytesIO())

    def check(self, *effects):
        with mock.patch("urllib.request.urlopen", side_effect=effects):
            return check_links.check("https://example.org")

    def test_failed_head_is_confirmed_with_get(self):
        ok = mock.MagicMock()
        ok.__enter__.return_value.status = 200
        self.assertEqual(self.check(self.http_error(500), ok), ("ok", 200))
        self.assertEqual(self.check(ConnectionResetError(), ConnectionResetError(), ok), ("ok", 200))

    def test_dead_and_blocked(self):
        self.assertEqual(self.check(self.http_error(404), self.http_error(404)), ("dead", 404))
        self.assertEqual(self.check(self.http_error(403), self.http_error(403)), ("blocked", 403))
        self.assertEqual(self.check(*[TimeoutError("timed out")] * 3), ("dead", "timed out"))

    def test_hackerone_pages(self):
        for data, expected in (
            ({"external_program": {"claimed": False}}, "unclaimed"),
            ({"external_program": {"claimed": True, "policy": ""}}, "without a policy"),
            ({"submission_state": "paused"}, "paused"),
        ):
            with self.subTest(data=data):
                self.assertIn(expected, check_links.hackerone_problem(data))
        self.assertIsNone(check_links.hackerone_problem({"submission_state": "open"}))


class DiscoverTests(unittest.TestCase):
    def test_table_cells_are_escaped(self):
        self.assertEqual(discover.cell("a | b\n<img>"), "a \\| b &lt;img>")
        self.assertEqual(discover.cell(""), "-")

    def test_parent_domains_are_known(self):
        self.assertTrue(discover.is_known("info.nrk.no", {"nrk.no"}))
        self.assertFalse(discover.is_known("example.no", {"nrk.no"}))
