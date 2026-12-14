import unittest

import yaml

from scripts import render


class DirectoryTests(unittest.TestCase):
    entry = dict(name="Example", url="https://example.org", platform="none",
                 visibility="public", type="bug-bounty", rewards=["money", "hall-of-fame"],
                 program_url="https://example.org/report")

    def test_summary_and_recognition_exclude_inactive_entries(self):
        rows = [self.entry, dict(self.entry, name="Uncertain", status="unknown"),
                dict(self.entry, name="Paused", status="paused"),
                dict(self.entry, name="Former", status="closed")]
        summary = render.render(rows).splitlines()[0]
        self.assertIn("4 navngitte", summary)
        self.assertIn("1 på pause", summary)
        self.assertIn("1 stengt", summary)
        self.assertIn("1 registrert som aktive", summary)
        self.assertIn("1 med usikker status", summary)
        self.assertIn("1 aktive offentlige", summary)
        self.assertEqual(render.hall_of_fame(rows), "- [Example](https://example.org/report)")

    def test_anonymous_entries_never_render_as_named(self):
        row = dict(platform="none", visibility="undisclosed", type="bug-bounty",
                   rewards=["hall-of-fame"])
        render.validate([row])
        self.assertIn("0 navngitte", render.render([row]))
        self.assertEqual(render.hall_of_fame([row]), "")
        for extra in (dict(type="rdp"), dict(comment="Name"), dict(url="https://example.org")):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                render.validate([dict(row, **extra)])

    def test_invalid_fields(self):
        for extra in (dict(launched="2026-00"), dict(launched="2026-13"), dict(stauts="unknown"),
                      dict(rewards=["money", "money"]), dict(source_name="Missing")):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                render.validate([dict(self.entry, **extra)])

    def test_unspecified_bounty_does_not_imply_cash(self):
        row = dict(self.entry, rewards=[])
        render.validate([row])
        self.assertIn("Unspecified", render.rewards(row))
        self.assertIn("0 aktive offentlige", render.render([row]))

    def test_missing_reference(self):
        row = self.entry.copy()
        del row["program_url"]
        with self.assertRaises(SystemExit):
            render.validate([row])

    def test_duplicate_yaml_field(self):
        with self.assertRaisesRegex(SystemExit, "duplicate field"):
            yaml.load("- status: unknown\n  status: active", Loader=render.ProgramLoader)

    def test_contact_only_has_no_implied_program(self):
        self.assertEqual(render.platform_program({"type": "contact-only"}), "-")
