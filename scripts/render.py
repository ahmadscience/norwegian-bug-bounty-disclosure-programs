#!/usr/bin/env python3
"""Validate programs.yaml and render the Norwegian tables and the Hall of
Fame list into README.md between markers.

Usage: render.py [--validate | --check]
"""

import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "programs.yaml"
README = ROOT / "README.md"
START = "<!-- programs:start -->"
END = "<!-- programs:end -->"
HOF_START = "<!-- halloffame:start -->"
HOF_END = "<!-- halloffame:end -->"

PLATFORMS = {
    "hackerone": ("HackerOne", "https://hackerone.com"),
    "intigriti": ("Intigriti", "https://intigriti.com"),
    "bugcrowd": ("Bugcrowd", "https://bugcrowd.com"),
    "yeswehack": ("YesWeHack", "https://yeswehack.com"),
    "synack": ("Synack", "https://synack.com"),
    "openbugbounty": ("Open Bug Bounty", "https://openbugbounty.org"),
    "none": None,
}
VISIBILITY = ("public", "private-known", "undisclosed")
TYPES = ("bug-bounty", "rdp", "vdp", "contact-only")
REWARDS = {
    "money": "💰 Penger",
    "hall-of-fame": "🏆 Hall of Fame",
    "swag": "👕 Profilartikler",
}
MONTHS = ["jan.", "feb.", "mars", "apr.", "mai", "juni", "juli", "aug.", "sep.", "okt.", "nov.", "des."]
STATUS = {
    "active": None,
    "unknown": "⚠️ Usikker",
    "paused": "⏸️ På pause",
    "closed": "🔴 Stengt",
}
SECTIONS = [
    ("Offentlige programmer", None,
     lambda p: p["type"] == "bug-bounty" and p["visibility"] == "public"),
    ("Private programmer", "Deltakelse krever invitasjon fra virksomheten eller plattformen.",
     lambda p: p["type"] == "bug-bounty" and p["visibility"] == "private-known"),
    ("Ansvarlig rapportering", "Virksomheter med publiserte retningslinjer for å melde fra om sårbarheter (VDP eller RDP), uten fast pengedusør.",
     lambda p: p["type"] in ("rdp", "vdp")),
    ("Kun kontaktinformasjon", "Virksomheter med en publisert sikkerhetskontakt, men uten egne retningslinjer vi kjenner til.",
     lambda p: p["type"] == "contact-only"),
]
LAUNCHED_RE = re.compile(r"^(<= )?\d{4}(-(0[1-9]|1[0-2]))?$")
TEXT_FIELDS = ("name", "unit", "source_name", "comment")
URL_FIELDS = ("url", "unit_url", "program_url", "source", "security_txt")
UNSAFE_TEXT_RE = re.compile(r"[|\[\]<>()`\\\n\r]")
LONG_DASH_RE = re.compile("[\u2013\u2014]")
URL_RE = re.compile(r"^https://[^\s|<>()\[\]`\\]+$")
UPDATED_RE = re.compile(r" · Sist oppdatert \d{4}-\d{2}-\d{2}")


def fail(index, msg):
    sys.exit(f"programs.yaml entry {index + 1}: {msg}")


class ProgramLoader(yaml.SafeLoader):
    """Reject repeated fields instead of silently keeping the last value."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            sys.exit(f"programs.yaml: duplicate field in mapping at line {node.start_mark.line + 1}")
        return mapping


def validate(programs):
    if not isinstance(programs, list):
        sys.exit("programs.yaml must be a list")
    allowed = TEXT_FIELDS + URL_FIELDS + ("platform", "visibility", "type", "rewards", "launched", "status")
    for i, p in enumerate(programs):
        if not isinstance(p, dict):
            fail(i, "must be a mapping")
        for key in p:
            if key not in allowed:
                fail(i, f"unknown field '{key}'")
        for key in ("platform", "visibility", "type", "rewards"):
            if key not in p:
                fail(i, f"missing '{key}'")
        for key in TEXT_FIELDS:
            if key in p and (not isinstance(p[key], str) or not p[key].strip() or UNSAFE_TEXT_RE.search(p[key])):
                fail(i, f"'{key}' must be plain text without |[]<>()` characters")
            if key in p and LONG_DASH_RE.search(p[key]):
                fail(i, f"'{key}' must not contain en or em dashes")
        for key in URL_FIELDS:
            if key in p and (not isinstance(p[key], str) or not URL_RE.match(p[key])):
                fail(i, f"'{key}' must be a plain https:// URL")
        if not isinstance(p["rewards"], list):
            fail(i, "'rewards' must be a list (may be empty)")
        if not isinstance(p["platform"], str) or p["platform"] not in PLATFORMS:
            fail(i, f"unknown platform '{p['platform']}'")
        if p["visibility"] not in VISIBILITY:
            fail(i, f"unknown visibility '{p['visibility']}'")
        if p["type"] not in TYPES:
            fail(i, f"unknown type '{p['type']}'")
        for r in p["rewards"]:
            if not isinstance(r, str) or r not in REWARDS:
                fail(i, f"unknown reward '{r}'")
        if len(set(p["rewards"])) != len(p["rewards"]):
            fail(i, "duplicate reward")
        for field, required in (("unit_url", "unit"), ("source_name", "source")):
            if field in p and required not in p:
                fail(i, f"'{field}' requires '{required}'")
        if p["visibility"] == "undisclosed":
            if p["type"] != "bug-bounty" or any(k in p for k in TEXT_FIELDS + URL_FIELDS):
                fail(i, "undisclosed entries must be anonymous bug bounties without text or links")
        elif "name" not in p or "url" not in p:
            fail(i, "missing 'name' or 'url'")
        elif not any(k in p for k in ("program_url", "security_txt", "source")):
            fail(i, "provide a program_url, security_txt or source")
        if "launched" in p and not LAUNCHED_RE.match(str(p["launched"])):
            fail(i, f"bad 'launched' value '{p['launched']}' (use YYYY, YYYY-MM or '<= YYYY')")
        if not isinstance(p.get("status", "active"), str) or p.get("status", "active") not in STATUS:
            fail(i, f"unknown status '{p['status']}'")
        if "money" in p["rewards"] and p["type"] != "bug-bounty":
            fail(i, "'money' reward requires type 'bug-bounty'")
        if p["type"] == "contact-only" and p["platform"] != "none":
            fail(i, "contact-only entries must have platform 'none' (use vdp/rdp for platform programs)")
        if p["visibility"] == "private-known" and "source" not in p and "program_url" not in p:
            fail(i, "private-known programs need a 'source' (or 'program_url') documenting them")
    seen = {}
    for i, p in enumerate(programs):
        if p["visibility"] == "undisclosed":
            continue
        key = (p["name"].lower(), p.get("unit", "").lower(), p["platform"], p["type"], p["visibility"])
        if key in seen:
            fail(i, f"duplicate of entry {seen[key] + 1}")
        seen[key] = i
    # Two entries pointing at the same program page are almost always a duplicate.
    pages = {}
    for i, p in enumerate(programs):
        if "program_url" in p:
            page = re.sub(r"^https://(www\.)?", "", p["program_url"].lower()).rstrip("/")
            if page in pages:
                fail(i, f"same program_url as entry {pages[page] + 1}")
            pages[page] = i


def link(text, url):
    return f"[{text}]({url})" if url else text


def company(p):
    out = link(p["name"], p["url"])
    if "unit" in p:
        out += " - " + link(p["unit"], p.get("unit_url"))
    state = p.get("status", "active")
    if state == "closed":
        out = f"~~{out}~~"
    if state != "active":
        out += f"<br>{STATUS[state]}"
    return out


def platform_program(p):
    """Link to the reporting page when known."""
    meta = PLATFORMS[p["platform"]]
    url = p.get("program_url")
    label = "Kontakt" if p["type"] == "contact-only" else "Retningslinjer"
    links = []
    if meta or url:
        links.append(link(meta[0] if meta else label, url))
    if p.get("security_txt") and p["security_txt"] != url:
        links.append(link("security.txt", p["security_txt"]))
    return "<br>".join(links) or "Ingen oppgitt"


def rewards(p):
    if not p["rewards"]:
        return "Ukjent" if p["type"] == "bug-bounty" else "Ingen oppgitt"
    labels = "<br>".join(REWARDS[r] for r in p["rewards"])
    return labels + " (ubekreftet)" if p.get("status") == "unknown" else labels


def month_year(value):
    prefix = ""
    if value.startswith("<= "):
        prefix, value = "<= ", value[3:]
    if "-" in value:
        year, month = value.split("-")
        return f"{prefix}{MONTHS[int(month) - 1]} {year}"
    return prefix + value


def details(p):
    # The data retains English translations after the Norwegian note.
    note = p.get("comment", "").partition(" / ")[0].strip()
    extra = []
    if "launched" in p:
        date = month_year(str(p["launched"])).replace("<= ", "senest ")
        extra.append(f"Lansert {date}")
    if "source" in p and p["source"] not in (p.get("program_url"), p.get("security_txt")):
        extra.append(link(p.get("source_name", "Kilde"), p["source"]))
    return "<br>".join(filter(None, (note, " · ".join(extra))))


def sort_key(p):
    return (p["visibility"] == "undisclosed", p.get("name", "").lower(), p.get("unit", ""), p["type"])


COLUMNS = [
    ("Virksomhet", company),
    ("Rapportering", platform_program),
    ("Dusør", rewards),
    ("Merknad og kilde", details),
]


def render_table(programs):
    lines = [
        "|" + "|".join(name for name, _ in COLUMNS) + "|",
        "|" + "|".join("---" for _ in COLUMNS) + "|",
    ]
    for p in sorted(programs, key=sort_key):
        lines.append("|" + "|".join(cell(p) for _, cell in COLUMNS) + "|")
    return "\n".join(lines)


def last_updated():
    """Date of the last commit touching the data file, or None outside git."""
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", DATA.name],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def undisclosed_note(programs):
    n = len(programs)
    return f"I tillegg er {n} private oppføringer uten navn utelatt fra tabellen og statistikken."


def render(programs):
    named = [p for p in programs if p["visibility"] != "undisclosed"]
    active = [p for p in named if p.get("status", "active") == "active"]
    unknown = sum(p.get("status") == "unknown" for p in named)
    paused = sum(p.get("status") == "paused" for p in named)
    closed = sum(p.get("status") == "closed" for p in named)
    public_money = [p for p in active if SECTIONS[0][2](p) and "money" in p["rewards"]]
    undisclosed = [p for p in programs if p["visibility"] == "undisclosed" and p.get("status") != "closed"]
    stats = (f"**{len(named)} navngitte oppføringer** · {len(active)} aktive"
             f" · {unknown} med usikker status · {paused} på pause")
    if closed:
        stats += f" · {closed} stengt"
    updated = last_updated()
    if updated:
        stats += f" · Sist oppdatert {updated}"
    parts = [stats, "💰 Pengedusør · 🏆 Offentlig anerkjennelse · 👕 Profilartikler · ⚠️ Usikker status · ⏸️ På pause"
             + (" · 🔴 Stengt" if closed else "")]
    for title, intro, match in SECTIONS:
        rows = [p for p in programs if match(p)]
        if rows:
            table = render_table(rows)
            if match is SECTIONS[0][2]:
                intro = f"Aktive programmer med pengedusør · **{len(public_money)}**"
            parts.append(f"## {title}\n\n" + (f"{intro}\n\n" if intro else "") + table)
        if match is SECTIONS[1][2] and undisclosed:
            parts.append(undisclosed_note(undisclosed))
    return "\n\n".join(parts)


def hall_of_fame(programs):
    """Bullet list of active programs that credit researchers publicly."""
    rows = sorted(
        (p for p in programs if p["visibility"] != "undisclosed" and "hall-of-fame" in p["rewards"]
         and p.get("status", "active") == "active"),
        key=sort_key,
    )
    lines = []
    for p in rows:
        name = p["name"] + (f" / {p['unit']}" if "unit" in p else "")
        lines.append(f"- {link(name, p.get('program_url') or p.get('security_txt') or p['url'])}")
    return "\n".join(lines)


def replace_between(text, start, end, body):
    if start not in text or end not in text:
        sys.exit(f"README.md is missing {start} / {end} markers")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return f"{before}{start}\n{body}\n{end}{after}"


def main():
    programs = yaml.load(DATA.read_text(encoding="utf-8"), Loader=ProgramLoader)
    validate(programs)
    if "--validate" in sys.argv:
        print(f"programs.yaml is valid ({len(programs)} programs)")
        return
    readme = README.read_text(encoding="utf-8")
    updated = replace_between(readme, START, END, render(programs))
    updated = replace_between(updated, HOF_START, HOF_END, hall_of_fame(programs))
    if "--check" in sys.argv:
        # The "last updated" date depends on commit timing, so it is not compared.
        if UPDATED_RE.sub("", updated) != UPDATED_RE.sub("", readme):
            sys.exit("README.md is out of date; run scripts/render.py")
        print("README.md is up to date")
        return
    README.write_text(updated, encoding="utf-8")
    print(f"Rendered {len(programs)} programs into README.md")


if __name__ == "__main__":
    main()
