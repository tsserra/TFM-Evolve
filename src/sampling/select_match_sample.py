"""Select a reproducible sample of StatsBomb matches and generate a manifest.

The script reads Bronze metadata (competitions/matches) without loading event or
lineup JSON files. It validates that required match-level files exist and writes
a CSV manifest with relative paths and traceability fields.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BRONZE_DIR = ROOT / "data" / "bronze" / "statsbomb"
DEFAULT_OUTPUT = ROOT / "data" / "samples" / "premier_league_2015_2016_mw1-2.csv"
DEFAULT_COMPETITION_ID = 2
DEFAULT_SEASON_ID = 27
DEFAULT_MATCHWEEKS = "1-2"

MANIFEST_FIELDS = [
    "competition_id",
    "competition_name",
    "season_id",
    "season_name",
    "match_week",
    "match_id",
    "match_date",
    "kick_off",
    "home_team_id",
    "home_team_name",
    "away_team_id",
    "away_team_name",
    "home_score",
    "away_score",
    "match_status",
    "match_status_360",
    "source_commit",
    "match_path",
    "events_path",
    "lineups_path",
    "events_available",
    "lineups_available",
]


def parse_matchweeks(value: str) -> list[int]:
    """Parse matchweek selection like '1-2' or '1,2,5-6'."""
    weeks: set[int] = set()
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start, end = int(start_text), int(end_text)
            if start > end:
                raise ValueError(f"Invalid matchweek range: {part}")
            weeks.update(range(start, end + 1))
        else:
            weeks.add(int(part))
    if not weeks:
        raise ValueError("At least one matchweek must be provided")
    return sorted(weeks)


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def resolve_competition(
    competitions: Iterable[dict], competition_id: int, season_id: int
) -> dict:
    for row in competitions:
        if row.get("competition_id") == competition_id and row.get("season_id") == season_id:
            return row
    raise ValueError(
        f"Competition/season not found in competitions.json: {competition_id}/{season_id}"
    )


def relative_path(path: Path, base: Path) -> str:
    return path.relative_to(base).as_posix()


def build_manifest_rows(
    matches: list[dict],
    competition: dict,
    matchweeks: list[int],
    bronze_dir: Path,
    source_commit: str,
) -> list[dict]:
    selected = [m for m in matches if m.get("match_week") in set(matchweeks)]
    selected.sort(key=lambda m: (m.get("match_week"), m.get("match_date"), m.get("kick_off"), m.get("match_id")))

    rows: list[dict] = []
    missing: list[str] = []
    for match in selected:
        match_id = match["match_id"]
        match_path = bronze_dir / "matches" / str(competition["competition_id"]) / f"{competition['season_id']}.json"
        events_path = bronze_dir / "events" / f"{match_id}.json"
        lineups_path = bronze_dir / "lineups" / f"{match_id}.json"
        events_available = events_path.exists()
        lineups_available = lineups_path.exists()
        if not events_available:
            missing.append(str(events_path))
        if not lineups_available:
            missing.append(str(lineups_path))

        rows.append(
            {
                "competition_id": competition["competition_id"],
                "competition_name": competition.get("competition_name"),
                "season_id": competition["season_id"],
                "season_name": competition.get("season_name"),
                "match_week": match.get("match_week"),
                "match_id": match_id,
                "match_date": match.get("match_date"),
                "kick_off": match.get("kick_off"),
                "home_team_id": match.get("home_team", {}).get("home_team_id"),
                "home_team_name": match.get("home_team", {}).get("home_team_name"),
                "away_team_id": match.get("away_team", {}).get("away_team_id"),
                "away_team_name": match.get("away_team", {}).get("away_team_name"),
                "home_score": match.get("home_score"),
                "away_score": match.get("away_score"),
                "match_status": match.get("match_status"),
                "match_status_360": match.get("match_status_360"),
                "source_commit": source_commit,
                "match_path": relative_path(match_path, ROOT),
                "events_path": relative_path(events_path, ROOT),
                "lineups_path": relative_path(lineups_path, ROOT),
                "events_available": events_available,
                "lineups_available": lineups_available,
            }
        )

    if missing:
        missing_preview = "\n".join(missing[:10])
        raise FileNotFoundError(
            "Missing required Bronze files for selected matches:\n" + missing_preview
        )

    if not rows:
        raise ValueError("No matches found for the requested competition/season/matchweeks")

    return rows


def write_manifest(rows: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows: list[dict], matchweeks: list[int]) -> str:
    weeks = sorted({row["match_week"] for row in rows})
    dates = [row["match_date"] for row in rows]
    return (
        f"matches={len(rows)} | matchweeks={weeks} (requested {matchweeks}) | "
        f"date_range={min(dates)}..{max(dates)} | "
        f"events_available={all(r['events_available'] for r in rows)} | "
        f"lineups_available={all(r['lineups_available'] for r in rows)}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bronze-dir", type=Path, default=DEFAULT_BRONZE_DIR)
    parser.add_argument("--competition-id", type=int, default=DEFAULT_COMPETITION_ID)
    parser.add_argument("--season-id", type=int, default=DEFAULT_SEASON_ID)
    parser.add_argument(
        "--matchweeks",
        default=DEFAULT_MATCHWEEKS,
        help="Matchweeks to include, e.g. '1-2' or '1,2,5-6'",
    )
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bronze_dir = args.bronze_dir.resolve()
    output_path = args.output if args.output.is_absolute() else (ROOT / args.output)
    matchweeks = parse_matchweeks(args.matchweeks)

    competitions = load_json(bronze_dir / "competitions.json")
    if not isinstance(competitions, list):
        raise ValueError("competitions.json must contain a list")
    competition = resolve_competition(competitions, args.competition_id, args.season_id)

    matches_path = bronze_dir / "matches" / str(args.competition_id) / f"{args.season_id}.json"
    matches = load_json(matches_path)
    if not isinstance(matches, list):
        raise ValueError(f"Matches file must contain a list: {matches_path}")

    commit_path = bronze_dir / "_source_commit.txt"
    source_commit = commit_path.read_text(encoding="utf-8").strip() if commit_path.exists() else ""

    rows = build_manifest_rows(matches, competition, matchweeks, bronze_dir, source_commit)
    write_manifest(rows, output_path)

    print("Sample manifest created.")
    print(f"Output: {output_path}")
    print(summarize(rows, matchweeks))
    print(f"Source commit: {source_commit or 'not found'}")


if __name__ == "__main__":
    main()
