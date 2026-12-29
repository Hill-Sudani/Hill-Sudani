#!/usr/bin/env python3
"""Refresh data/contributions.json from GitHub's contribution calendar.

    GITHUB_TOKEN=... python scripts/fetch_contributions.py

Run daily by .github/workflows/refresh-contributions.yml, followed by
scripts/generate_assets.py. Exits with an error, leaving the file untouched,
if GitHub returns anything other than a full year of consecutive days.
"""

from __future__ import annotations

import datetime
import json
import os
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "contributions.json"
LOGIN = "Hill-Sudani"
LEVELS = {"NONE": "0", "FIRST_QUARTILE": "1", "SECOND_QUARTILE": "2",
          "THIRD_QUARTILE": "3", "FOURTH_QUARTILE": "4"}
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionLevel } } } } } }"""


def main() -> int:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                 "Content-Type": "application/json",
                 "User-Agent": "contribution-grid"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        sys.exit(f"GitHub API error: {payload['errors']}")

    weeks = [w["contributionDays"] for w in payload["data"]["user"]
             ["contributionsCollection"]["contributionCalendar"]["weeks"]]
    days = [d for week in weeks for d in week]
    if len(days) < 365:
        sys.exit(f"expected a full year, got {len(days)} days")
    start = datetime.date.fromisoformat(days[0]["date"])
    consecutive = all(d["date"] == str(start + datetime.timedelta(days=i))
                      for i, d in enumerate(days))
    if start.weekday() != 6 or not consecutive or any(len(w) != 7 for w in weeks[:-1]):
        sys.exit("calendar is not whole weeks of consecutive days starting on a Sunday")

    previous = json.loads(OUT.read_text(encoding="utf-8"))
    data = {
        "_comment": previous["_comment"],
        "start": str(start),
        "weeks": ["".join(LEVELS[d["contributionLevel"]] for d in w) for w in weeks],
    }
    OUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {len(days)} days, {days[0]['date']} to {days[-1]['date']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
