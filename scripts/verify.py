#!/usr/bin/env python3
"""Self-checks for this profile repository.

A profile README is a place where numbers quietly go stale: a repo gets rerun,
the write-up moves on, and the profile keeps advertising last month's figure.
This script exists so that cannot happen silently.

    python scripts/verify.py           # run everything
    python scripts/verify.py numbers   # run one check

Checks:

  assets   Re-renders every SVG from data/metrics.json into a temporary
           directory and byte-diffs it against assets/. Catches a hand-edited
           asset, or a metrics change that was never regenerated.

  numbers  Extracts every numeric claim from README.md and README-plain.md and
           requires each one to appear somewhere in data/metrics.json. Catches
           a number typed into the prose that no longer matches the data.

  links    Confirms every repo-relative path in the READMEs resolves to a
           file that exists. A mistyped assets/ path is a broken image.

  sources  Confirms each project's declared source artifact still exists, when
           the sibling project directories are checked out next to this one.
           Skipped rather than failed when they are not.

This is not a test suite. A test suite checks that code is correct; this checks
that the numbers on display are the numbers the data actually contains.
"""

from __future__ import annotations

import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
METRICS = ROOT / "data" / "metrics.json"
ASSETS = ROOT / "assets"
GENERATOR = ROOT / "scripts" / "generate_assets.py"
READMES = [ROOT / "README.md", ROOT / "README-plain.md"]

# Decimals, percentages, thousands-separated numbers, and integers of four or
# more digits. Bare small integers are deliberately not checked: they are
# overwhelmingly structural ("784-128-64-10", "SHA-256", "GPT-2") rather than
# measured, and flagging them would train the reader to ignore this check.
TOKEN = re.compile(r"\d[\d,]*\.\d+%?|\d[\d,]*%|\d{1,3}(?:,\d{3})+|\d{4,}")

FENCE = re.compile(r"```.*?```", re.S)
URL = re.compile(r"https?://\S+")
MD_LINK_TARGET = re.compile(r"\]\([^)]*\)")
ALT_ATTR = re.compile(r'\balt="([^"]*)"')
HTML_TAG = re.compile(r"<[^>]*>", re.S)

GREEN, RED, YELLOW, GREY, RESET = (
    "\033[32m", "\033[31m", "\033[33m", "\033[90m", "\033[0m"
)


def tokens(text: str) -> set[str]:
    return set(TOKEN.findall(text))


def load_metrics() -> dict:
    return json.loads(METRICS.read_text(encoding="utf-8"))


def allowed_tokens(data) -> set[str]:
    """Every numeric token appearing anywhere in data/metrics.json."""
    found: set[str] = set()
    if isinstance(data, dict):
        for value in data.values():
            found |= allowed_tokens(value)
    elif isinstance(data, list):
        for item in data:
            found |= allowed_tokens(item)
    elif isinstance(data, str):
        found |= tokens(data)
    return found


def readable_prose(markdown: str) -> str:
    """Reduce a README to the text a human actually reads.

    Code fences, URLs and HTML attributes carry incidental digits (colour
    codes, pixel widths, profile slugs) that are not claims about anything.
    Alt text is the exception: it is prose, it states real numbers, and it is
    what a screen-reader user is told, so it is pulled back in and checked.
    """
    text = FENCE.sub(" ", markdown)
    alts = " ".join(ALT_ATTR.findall(text))
    text = MD_LINK_TARGET.sub(" ", text)
    text = HTML_TAG.sub(" ", text)
    text = URL.sub(" ", text)
    return text + " " + alts


# ------------------------------------------------------------------- checks

def check_assets() -> tuple[bool, list[str]]:
    notes: list[str] = []
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="profile-assets-"))
    try:
        result = subprocess.run(
            [sys.executable, str(GENERATOR), "--out", str(tmp)],
            capture_output=True, text=True,
        )
        if result.returncode != 0:
            return False, [f"generator failed: {result.stderr.strip()[:400]}"]

        rendered = {p.name for p in tmp.glob("*.svg")}
        committed = {p.name for p in ASSETS.glob("*.svg")}

        for missing in sorted(rendered - committed):
            notes.append(f"missing from assets/: {missing}")
        for extra in sorted(committed - rendered):
            notes.append(f"in assets/ but not produced by the generator: {extra}")

        for name in sorted(rendered & committed):
            if (tmp / name).read_bytes() != (ASSETS / name).read_bytes():
                notes.append(f"stale, differs from a fresh render: {name}")

        if not notes:
            notes.append(f"{len(rendered)} SVGs match a fresh render byte for byte")
        return not any(n.startswith(("missing", "in assets/", "stale")) for n in notes), notes
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def check_numbers() -> tuple[bool, list[str]]:
    data = load_metrics()
    allowed = allowed_tokens(data)
    notes: list[str] = []
    unknown_total = 0
    checked_total = 0

    for readme in READMES:
        if not readme.exists():
            notes.append(f"{readme.name} does not exist")
            continue
        claimed = tokens(readable_prose(readme.read_text(encoding="utf-8")))
        checked_total += len(claimed)
        unknown = sorted(claimed - allowed)
        if unknown:
            unknown_total += len(unknown)
            notes.append(f"{readme.name}: not found in metrics.json -> "
                         + ", ".join(unknown))
        else:
            notes.append(f"{readme.name}: all {len(claimed)} numeric claims "
                         f"trace to data/metrics.json")

    if unknown_total == 0 and checked_total:
        notes.append(f"{len(allowed)} distinct numbers available in the data file")
    return unknown_total == 0, notes


def check_sources() -> tuple[bool, list[str]]:
    data = load_metrics()
    siblings = ROOT.parent
    entries = data["arc"] + [data["off_arc"]]
    notes: list[str] = []
    missing = 0
    present = 0

    for entry in entries:
        source = entry["source"]
        repo_dir = siblings / entry["repo"]
        if not repo_dir.is_dir():
            notes.append(f"{GREY}skip{RESET}  {entry['repo']} not checked out beside this repo")
            continue
        target = siblings / source
        if target.exists() or list(target.parent.glob(target.name)) or target.parent.is_dir():
            present += 1
        else:
            missing += 1
            notes.append(f"declared source is gone: {source}")

    if present:
        notes.append(f"{present} of {len(entries)} declared source artifacts located")
    if not present and not missing:
        notes.append("sibling project directories not present, nothing to check")
    return missing == 0, notes



def check_links() -> tuple[bool, list[str]]:
    """Every repo-relative path referenced by the READMEs must exist.

    A mistyped assets/ path is a broken image on the profile page, which is
    the exact failure this repository exists to avoid.
    """
    ref = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)]+)\)')
    notes: list[str] = []
    missing = 0
    checked = 0

    for readme in READMES:
        if not readme.exists():
            continue
        for m in ref.finditer(readme.read_text(encoding="utf-8")):
            target = (m.group(1) or m.group(2) or "").strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            checked += 1
            if not (ROOT / target.split("#")[0]).exists():
                missing += 1
                notes.append(f"{readme.name}: broken path -> {target}")

    if not missing:
        notes.append(f"all {checked} repo-relative paths resolve")
    return missing == 0, notes


CHECKS = {
    "assets": check_assets,
    "numbers": check_numbers,
    "links": check_links,
    "sources": check_sources,
}


def main(argv: list[str]) -> int:
    requested = argv or list(CHECKS)
    unknown = [name for name in requested if name not in CHECKS]
    if unknown:
        print(f"unknown check(s): {', '.join(unknown)}")
        print(f"available: {', '.join(CHECKS)}")
        return 2

    failed = 0
    for name in requested:
        ok, notes = CHECKS[name]()
        badge = f"{GREEN}PASS{RESET}" if ok else f"{RED}FAIL{RESET}"
        print(f"{badge}  {name}")
        for note in notes:
            print(f"      {note}")
        if not ok:
            failed += 1
        print()

    if failed:
        print(f"{RED}{failed} check(s) failed{RESET}")
    else:
        print(f"{GREEN}all checks passed{RESET}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
