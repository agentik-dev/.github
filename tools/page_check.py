#!/usr/bin/python3
"""The public pages' lines: what profile/ and site/ may say (packet ux6-public-pages).

Run: tools/page_check.py   write nothing; one line per finding, `path:line: R<n>: detail`;
                           exit 1 on any finding, else 0 with no output.

R1  no page gives `make install` as a route: each tool installs by `agentik setup <tool>`;
    and none says a tool has no command line tool, since each has one. The profile's relay
    section names relay's own install, a `go install` line or its README's `#install`, since
    setup places no relay command (review 1, F1).
R2  the leaving page leads with `agentik remove --all --dry-run`, then `agentik remove --all`,
    both before its first `rm`, and keeps its `## What stays` table. After the remove step it
    names `agentik-relay`, which remove keeps, being go-installed (review 1, F2).
R3  no page names unattended work by the clock: no `night`, in any case (a run, unattended).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("profile", "site")
TEXT = {".md", ".html", ".txt", ".csv"}


def pages() -> list[Path]:
    """Every text file under the public folders, in a stable order."""
    out = []
    for top in PAGES:
        for path in sorted((ROOT / top).rglob("*")):
            if path.is_file() and path.suffix in TEXT:
                out.append(path)
    return out


def lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


PROFILE = "profile/README.md"
RELAY = "### [agentik-relay]"


def section(text: list[str], head: str) -> tuple[int, list[str]]:
    """The 1-based line of the heading that starts with head, and its lines to the next heading."""
    start = first(text, lambda l: l.startswith(head))
    if not start:
        return 0, []
    body = []
    for line in text[start:]:
        if line.startswith(("## ", "### ")):
            break
        body.append(line)
    return start, body


def r1(path: Path, text: list[str]) -> list[tuple[int, str]]:
    out = []
    for n, line in enumerate(text, 1):
        if "make install" in line:
            out.append((n, "`make install` as an install route; use `agentik setup <tool>`"))
        if "no command line tool" in line:
            out.append((n, "says a tool has no command line tool; each has one"))
    if path.relative_to(ROOT).as_posix() == PROFILE:
        start, body = section(text, RELAY)
        if start and not any("go install" in l or "#install" in l for l in body):
            out.append((start, "the relay section names no `go install` or `#install`; "
                               "setup places no relay command"))
    return out


LEAVING = "profile/leaving.md"
RM = re.compile(r"(^|[;&|]\s*|\bdo\s+|\bthen\s+)rm\s")


def first(text: list[str], match) -> int:
    """The 1-based number of the first line that matches, else 0."""
    return next((n for n, line in enumerate(text, 1) if match(line)), 0)


def r2(path: Path, text: list[str]) -> list[tuple[int, str]]:
    if path.relative_to(ROOT).as_posix() != LEAVING:
        return []
    dry = first(text, lambda l: "agentik remove --all --dry-run" in l)
    full = first(text, lambda l: re.search(r"agentik remove --all(?! --dry-run)", l))
    rm = first(text, lambda l: RM.search(l.strip()))
    out = []
    if not dry:
        out.append((1, "no `agentik remove --all --dry-run`"))
    elif rm and rm < dry:
        out.append((rm, "an `rm` before `agentik remove --all --dry-run`"))
    if not full or full < dry:
        out.append((full or 1, "no `agentik remove --all` after its dry run"))
    elif rm and rm < full:
        out.append((rm, "an `rm` before `agentik remove --all`"))
    if full and not any("agentik-relay" in l for l in text[full:]):
        out.append((full, "nothing after `agentik remove --all` names `agentik-relay`, "
                          "which remove keeps"))
    if not first(text, lambda l: l.strip() == "## What stays"):
        out.append((1, "no `## What stays` table"))
    return out


def r3(path: Path, text: list[str]) -> list[tuple[int, str]]:
    return [(n, "`night`; say unattended or a run")
            for n, line in enumerate(text, 1) if "night" in line.lower()]


CHECKS = (r1, r2, r3)


def main() -> int:
    found = []
    for path in pages():
        text = lines(path)
        rel = path.relative_to(ROOT)
        for check in CHECKS:
            for n, detail in check(path, text):
                found.append(f"{rel}:{n}: {check.__name__.upper()}: {detail}")
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
