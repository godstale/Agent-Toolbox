#!/usr/bin/env python3
"""Refresh GitHub star counts for every catalog entry with a github.com URL.

For each distinct repository this script:
  1. reads ``stargazers_count`` via ``gh api repos/<owner>/<repo>`` (``gh`` must be signed in),
  2. appends a dated snapshot to ``data/stars_history.json`` (one snapshot per day; re-running
     on the same day replaces that day's snapshot),
  3. writes ``stars`` and ``stars_week_delta`` into ``data/tools.json`` plus
     ``meta.stars_updated_at``.

``stars_week_delta`` compares against the newest snapshot that is at least 7 days old. Until such a
snapshot exists it is ``null``. Renamed repos are followed by the GitHub API redirect; when the
catalog URL was changed to the new name, add ``"renames": {"new/owner-repo": "old/owner-repo"}`` (lower-case)
to ``data/stars_history.json`` so the week delta still finds the old key in older snapshots. Missing,
private, or otherwise unreadable repos are reported and keep their previous values - they never
make the script fail.

After running this, run ``python scripts/build_docs.py`` to regenerate docs.

Usage: python scripts/update_stars.py [--date YYYY-MM-DD] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "tools.json"
HISTORY_FILE = ROOT / "data" / "stars_history.json"
DELTA_DAYS = 7
MAX_WORKERS = 6


def repo_key(url: str) -> str | None:
    """Return 'owner/repo' (lower-cased) for a github.com repository URL, else None."""
    parsed = urlparse(url)
    if parsed.netloc.lower() not in ("github.com", "www.github.com"):
        return None
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) < 2:
        return None  # profile / org page, not a repository
    owner, repo = parts[0], parts[1]
    if repo.endswith(".git"):
        repo = repo[:-4]
    if owner.lower() in ("topics", "orgs", "features", "marketplace", "sponsors", "settings"):
        return None
    return f"{owner}/{repo}".lower()


def fetch_stars(key: str) -> tuple[str, int | None, str]:
    """Return (key, stars or None, note). Never raises."""
    try:
        proc = subprocess.run(
            ["gh", "api", f"repos/{key}", "--jq", ".stargazers_count"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
    except FileNotFoundError:
        return key, None, "gh CLI not found"
    except subprocess.TimeoutExpired:
        return key, None, "timeout"
    if proc.returncode != 0:
        msg = (proc.stderr or proc.stdout).strip().splitlines()
        return key, None, msg[0][:160] if msg else f"gh exited {proc.returncode}"
    try:
        return key, int(proc.stdout.strip()), ""
    except ValueError:
        return key, None, f"unexpected output: {proc.stdout.strip()[:80]!r}"


def load_history() -> dict:
    if HISTORY_FILE.exists():
        hist = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        hist.setdefault("snapshots", [])
        return hist
    return {"snapshots": []}


def baseline_snapshot(history: dict, today: date) -> dict | None:
    """Newest snapshot dated at least DELTA_DAYS before today."""
    cutoff = (today - timedelta(days=DELTA_DAYS)).isoformat()
    older = [s for s in history["snapshots"] if s["date"] <= cutoff]
    return max(older, key=lambda s: s["date"]) if older else None


def baseline_count(history: dict, base_stars: dict, key: str) -> int | None:
    """Star count of ``key`` in the baseline snapshot, following ``renames`` aliases (new -> old)."""
    if key in base_stars:
        return base_stars[key]
    seen = {key}
    while key in history.get("renames", {}):
        key = history["renames"][key].lower()
        if key in seen:
            break
        seen.add(key)
        if key in base_stars:
            return base_stars[key]
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", default=date.today().isoformat(), help="snapshot date (default: today)")
    ap.add_argument("--dry-run", action="store_true", help="fetch and report, but write nothing")
    args = ap.parse_args()
    today = date.fromisoformat(args.date)

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    history = load_history()

    keys: dict[str, None] = {}
    for t in data["tools"]:
        k = repo_key(t["url"])
        if k:
            keys[k] = None
    repos = list(keys)
    print(f"{len(repos)} distinct GitHub repos from {len(data['tools'])} entries")

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        results = list(pool.map(fetch_stars, repos))

    stars: dict[str, int] = {}
    failures: list[tuple[str, str]] = []
    for key, n, note in results:
        if n is None:
            failures.append((key, note))
        else:
            stars[key] = n

    if not stars and failures:
        print("No star counts could be fetched - leaving data untouched.", file=sys.stderr)
        for key, note in failures[:5]:
            print(f"  {key}: {note}", file=sys.stderr)
        return 0

    # Snapshot: only repos that were read successfully. Keep earlier counts for failed repos out of
    # today's snapshot so history never contains invented values.
    snaps = [s for s in history["snapshots"] if s["date"] != today.isoformat()]
    snaps.append({"date": today.isoformat(), "stars": dict(sorted(stars.items()))})
    snaps.sort(key=lambda s: s["date"])
    history["snapshots"] = snaps

    base = baseline_snapshot(history, today)
    base_stars = base["stars"] if base else {}

    updated = 0
    for t in data["tools"]:
        k = repo_key(t["url"])
        if not k or k not in stars:
            continue
        t["stars"] = stars[k]
        before = baseline_count(history, base_stars, k)
        t["stars_week_delta"] = stars[k] - before if before is not None else None
        updated += 1
    data["meta"]["stars_updated_at"] = today.isoformat()

    if not args.dry_run:
        DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        HISTORY_FILE.write_text(json.dumps(history, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(
        f"Updated {updated} entries ({len(stars)} repos) · baseline: "
        f"{base['date'] if base else 'none yet (week delta empty)'} · failures: {len(failures)}"
        + (" · dry-run" if args.dry_run else "")
    )
    for key, note in failures:
        print(f"  FAILED {key}: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
