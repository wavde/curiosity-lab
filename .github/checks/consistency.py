#!/usr/bin/env python3
"""Checks that the README agrees with the experiments that exist.

  - every experiment folder (one holding index.html) has a numbered README entry with a
    Play link to its page and a link to its file, and every entry has a folder;
  - "<n> experiments" / "all <n> experiments" claims match;
  - each page has a <title> and a viewport tag, so it plays on a phone;
  - the repo has a LICENSE, relative links resolve and no tracked file has an em or en dash.
Usage (repo root): python .github/checks/consistency.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()
SITE = "https://wavde.github.io/curiosity-lab/"
ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
        "eighteen", "nineteen", "twenty"]
NUMBER = r"(\d+|" + "|".join(ONES) + r")"
fails: list[str] = []


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8").replace("\r\n", "\n")


out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
files = [f for f in out.stdout.splitlines() if (ROOT / f).is_file()]
experiments = sorted(f.split("/")[0] for f in files if re.fullmatch(r"[\w-]+/index\.html", f))
N = len(experiments)

readme = read("README.md")
entries = re.findall(r"^\d+\. \*\*(.+?)\*\*(.*?)(?=^\d+\. |^## )", readme, re.MULTILINE | re.DOTALL)
linked = []
for title, body in entries:
    play = re.search(re.escape(SITE) + r"([\w-]+)/", body)
    if not play:
        fails.append(f"README: {title} has no Play link")
        continue
    linked.append(play[1])
    if f"]({play[1]}/index.html)" not in body:
        fails.append(f"README: {title} should link {play[1]}/index.html")
for what, items in [("no README entry for", sorted(set(experiments) - set(linked))),
                    ("README entry with no folder:", sorted(set(linked) - set(experiments))),
                    ("listed twice:", sorted({x for x in linked if linked.count(x) > 1}))]:
    if items:
        fails.append(f"README: {what} {', '.join(items)}")

for m in re.finditer(rf"\b{NUMBER}\s+(?:[\w-]+\s+)?experiments?\b", readme, re.IGNORECASE):
    n = int(m[1]) if m[1].isdigit() else ONES.index(m[1].lower())
    if n != N:
        fails.append(f'README: says "{m[0]}" but there are {N} experiments')

for e in experiments:
    page = read(f"{e}/index.html")
    if not re.search(r"<title>[^<]+</title>", page):
        fails.append(f"{e}/index.html: no <title>")
    if 'name="viewport"' not in page:
        fails.append(f"{e}/index.html: no viewport meta tag")

if "LICENSE" not in files:
    fails.append("no LICENSE file")
for f in files:
    if f.endswith(".md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", read(f)):
            target = target.split("#")[0]
            if target and not re.match(r"[a-z]+:", target) and not ((ROOT / f).parent / target).exists():
                fails.append(f"{f}: broken relative link: {target}")
    for i, line in enumerate(read(f).splitlines(), 1):
        if re.search("[\u2013\u2014]", line):
            fails.append(f"{f}:{i}: em/en dash: {line.strip()[:80]}")

if fails:
    print(f"{len(fails)} consistency problem(s):\n" + "\n".join(fails), file=sys.stderr)
    sys.exit(1)
print(f"Consistency: {N} experiments; README entries, pages, license, links and dashes agree.")
