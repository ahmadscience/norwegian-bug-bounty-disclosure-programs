#!/usr/bin/env python3
"""Check every URL in programs.yaml and report dead links.

A link counts as dead on 404/410, or when the connection fails twice (DNS, TLS,
refused, timeout). 401/403/429/5xx are reported as "blocked" only, since many
sites reject automated requests from CI runners.

Listed security.txt files are also parsed (RFC 9116) and reported if they lack a
Contact, their Expires date has passed or it is less than 30 days away. HackerOne
pages are checked for being unclaimed or paused. Both are reported, never fatal.

Usage: check_links.py [--strict] [--discover]
  --strict    exit non-zero on dead links
  --discover  also look for /.well-known/security.txt on entries without one
"""

import http.client
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import securitytxt  # noqa: E402
from render import URL_FIELDS  # noqa: E402

UA = securitytxt.UA
DEAD_CODES = {404, 410}


def check(url):
    reason = ""
    for method in ("HEAD", "GET", "GET"):  # the second GET retries connection failures
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return "ok", resp.status
        except urllib.error.HTTPError as e:
            if method == "HEAD":
                continue  # some servers mishandle HEAD
            return ("dead" if e.code in DEAD_CODES else "blocked"), e.code
        except (urllib.error.URLError, socket.timeout, http.client.HTTPException, OSError) as e:
            reason = str(getattr(e, "reason", e))[:80]
    return "dead", reason or "unreachable"


def find_security_txt(url):
    """Return the security.txt URL for a site if it serves a valid-looking one."""
    hit = securitytxt.fetch("/".join(url.split("/")[:3]) + "/.well-known/security.txt", timeout=20)
    return hit[0] if hit and hit[0].startswith("https://") else None


def report(text):
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text + "\n")


def hackerone_problem(data):
    """Describe why a HackerOne page is not an open program, or return None."""
    external = data.get("external_program")
    if external:
        if not external.get("claimed"):
            return "unclaimed directory page, not a program run by the organization"
        if not (external.get("policy") or external.get("policy_url") or external.get("disclosure_email")):
            return "claimed page without a policy or contact"
    if data.get("submission_state") not in (None, "open"):
        return f"submissions {data['submission_state']}"
    return None


def hackerone_problems(programs):
    """Report listed HackerOne pages that are unclaimed, empty or paused."""
    handles = {}
    for p in programs:
        match = re.match(r"https://hackerone\.com/([\w-]+)", p.get("program_url", ""))
        if match:
            handles[match[1]] = p

    def lookup(handle):
        req = urllib.request.Request(f"https://hackerone.com/{handle}",
                                     headers={"User-Agent": UA, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return hackerone_problem(json.load(resp))
        except (http.client.HTTPException, OSError, ValueError):
            return "could not be read (private or blocked)"

    with ThreadPoolExecutor(max_workers=8) as pool:
        found = dict(zip(handles, pool.map(lookup, handles)))
    lines = [f"- {h} (listed as {handles[h].get('status', 'active')}): {issue}" for h, issue in found.items() if issue]
    report(f"\nHackerOne notes for {len(lines)} of {len(handles)} listed pages:\n" + "\n".join(lines))


def security_txt_problems(programs):
    """Parse every listed security.txt and report RFC 9116 problems and upcoming expiry."""
    urls = sorted({p["security_txt"] for p in programs if "security_txt" in p})
    with ThreadPoolExecutor(max_workers=16) as pool:
        bodies = dict(zip(urls, pool.map(lambda u: securitytxt.fetch(u, timeout=20), urls)))
    lines = []
    for url in urls:
        hit = bodies[url]
        if hit:
            parsed = securitytxt.parse(hit[1])
            issues = securitytxt.problems(parsed)
            if securitytxt.expires_soon(parsed):
                issues.append(f"expires soon ({parsed['expires_at'].date()})")
        else:
            issues = ["not a security.txt (or unreachable)"]
        if issues:
            lines.append(f"- {url}: {', '.join(issues)}")
    report(f"\nsecurity.txt problems in {len(lines)} of {len(urls)} listed files:\n" + "\n".join(lines))


def discover(programs):
    todo = [p for p in programs if "url" in p and "security_txt" not in p]
    with ThreadPoolExecutor(max_workers=16) as pool:
        found = list(pool.map(lambda p: find_security_txt(p["url"]), todo))
    lines = [f"- {p['name']}{' / ' + p['unit'] if 'unit' in p else ''}: {u}" for p, u in zip(todo, found) if u]
    report(f"\nsecurity.txt found for {len(lines)} of {len(todo)} entries without one:\n" + "\n".join(lines))


def main():
    programs = yaml.safe_load((ROOT / "programs.yaml").read_text(encoding="utf-8"))
    owners, active = {}, set()
    for p in programs:
        for key in URL_FIELDS:
            if key in p:
                owners.setdefault(p[key], []).append(f"{p.get('name', '(undisclosed)')}.{key}")
                if p.get("status", "active") == "active":
                    active.add(p[key])
    urls = sorted(owners)
    with ThreadPoolExecutor(max_workers=32) as pool:
        results = dict(zip(urls, pool.map(check, urls)))

    lines = ["| Status | Code | URL | Used by |", "|---|---|---|---|"]
    counts = {"ok": 0, "blocked": 0, "dead": 0}
    for url in urls:
        state, code = results[url]
        counts[state] += 1
        if state != "ok":
            lines.append(f"| {state} | {code} | {url} | {', '.join(dict.fromkeys(owners[url]))} |")
    summary = (f"Checked {len(urls)} URLs: {counts['ok']} ok, {counts['blocked']} blocked, "
               f"{counts['dead']} dead\n\n" + "\n".join(lines))
    report(summary)
    security_txt_problems(programs)
    hackerone_problems(programs)
    if "--discover" in sys.argv:
        discover(programs)
    # Entries already marked unknown/closed are listed but don't fail the run.
    if "--strict" in sys.argv and any(results[u][0] == "dead" for u in active):
        sys.exit(1)


if __name__ == "__main__":
    main()
