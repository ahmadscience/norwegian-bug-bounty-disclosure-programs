import re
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
        directory = render.render(rows)
        summary = directory.splitlines()[0]
        self.assertIn("4 navngitte", summary)
        self.assertIn("1 på pause", summary)
        self.assertIn("1 stengt", summary)
        self.assertIn("1 aktive", summary)
        self.assertIn("1 med usikker status", summary)
        self.assertIn("Aktive programmer med pengedusør · **1**", directory)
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

    def test_compact_table_preserves_references_and_norwegian_notes(self):
        row = dict(self.entry, comment="Norsk tekst / English text", launched="<= 2020",
                   security_txt="https://example.org/security.txt", source="https://example.org/news")
        table = render.render_table([row])
        self.assertTrue(all(line.count("|") == 5 for line in table.splitlines()))
        self.assertIn("Norsk tekst", table)
        self.assertNotIn("English text", table)
        self.assertIn("Lansert senest 2020", table)
        for field in ("url", "program_url", "security_txt", "source"):
            self.assertIn(f"({row[field]})", table)

    def test_same_link_appears_only_once_in_reporting_and_notes(self):
        row = dict(self.entry, source=self.entry["program_url"], comment="Bare norsk")
        table = render.render_table([row])
        self.assertEqual(table.count(row["program_url"]), 1)
        self.assertIn("Bare norsk", table)

    def test_invalid_fields(self):
        for extra in (dict(launched="2026-00"), dict(launched="2026-13"), dict(stauts="unknown"),
                      dict(rewards=["money", "money"]), dict(source_name="Missing")):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                render.validate([dict(self.entry, **extra)])

    def test_unspecified_bounty_does_not_imply_cash(self):
        row = dict(self.entry, rewards=[])
        render.validate([row])
        self.assertIn("Ukjent", render.rewards(row))
        self.assertIn("Aktive programmer med pengedusør · **0**", render.render([row]))

    def test_missing_reference(self):
        row = self.entry.copy()
        del row["program_url"]
        with self.assertRaises(SystemExit):
            render.validate([row])

    def test_duplicate_yaml_field(self):
        with self.assertRaisesRegex(SystemExit, "duplicate field"):
            yaml.load("- status: unknown\n  status: active", Loader=render.ProgramLoader)

    def test_contact_only_has_no_implied_program(self):
        self.assertEqual(render.platform_program({"type": "contact-only", "platform": "none"}), "Ingen oppgitt")

    def test_labels_are_readable_without_icons(self):
        row = dict(self.entry, status="unknown", rewards=["money"])
        self.assertIn("Usikker", render.company(row))
        self.assertEqual(render.rewards(row), "💰 Penger (ubekreftet)")

    def test_norwegian_months(self):
        self.assertEqual(render.month_year("2022-07"), "juli 2022")
        self.assertEqual(render.month_year("<= 2020-03"), "<= mars 2020")

    def test_long_dashes_are_rejected_in_notes(self):
        for dash in ("\u2013", "\u2014"):
            with self.subTest(dash=dash), self.assertRaises(SystemExit):
                render.validate([dict(self.entry, comment=f"Tekst {dash} mer")])

    def test_public_text_has_no_long_dashes(self):
        files = [*render.ROOT.glob("*.md"), render.DATA, render.ROOT / "CITATION.cff",
                 *(render.ROOT / ".github").rglob("*.md"), *(render.ROOT / ".github").rglob("*.yml")]
        for path in files:
            with self.subTest(path=path.name):
                self.assertNotRegex(path.read_text(encoding="utf-8"), render.LONG_DASH_RE)

    def test_readme_section_links_resolve(self):
        text = render.README.read_text(encoding="utf-8")
        headings = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}
        self.assertLessEqual(set(re.findall(r"\]\(#([^)]+)\)", text)), headings)
