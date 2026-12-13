"""Select a reproducible sample of StatsBomb matches and generate a manifest.

The script reads Bronze metadata (competitions/matches) without loading event or
lineup JSON files. It validates that required match-level files exist and writes
a CSV manifest with relative paths and traceability fields.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BRONZE_DIR = ROOT / "data" / "bronze" / "statsbomb"
DEFAULT_COMPETITION_ID = 2
DEFAULT_SEASON_ID = 27
DEFAULT_MATCHWEEKS = "1-2"
DEFAULT_OUTPUT_NAME = "premier_league_2015_2016_mw1-2.csv"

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


def slugify(value: str) -> str:
    text = re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")
    return text or "competition"


def format_matchweeks(matchweeks: list[int]) -> str:
    ranges: list[str] = []
    start = prev = matchweeks[0]
    for week in matchweeks[1:]:
        if week == prev + 1:
            prev = week
            continue
        ranges.append(f"{start}-{prev}" if start != prev else str(start))
        start = prev = week
    ranges.append(f"{start}-{prev}" if start != prev else str(start))
    return "_".join(ranges).replace("-", "-")


def matchweek_label(matchweeks: list[int]) -> str:
    parts: list[str] = []
    start = prev = matchweeks[0]
    for week in matchweeks[1:]:
        if week == prev + 1:
            prev = week
            continue
        parts.append(f"{start}-{prev}" if start != prev else str(start))
        start = prev = week
    parts.append(f"{start}-{prev}" if start != prev else str(start))
    return "mw" + "_".join(parts)


def default_output_path(competition: dict, matchweeks: list[int]) -> Path:
    if (
        competition.get("competition_id") == DEFAULT_COMPETITION_ID
        and competition.get("season_id") == DEFAULT_SEASON_ID
        and matchweeks == parse_matchweeks(DEFAULT_MATCHWEEKS)
    ):
        return ROOT / "data" / "samples" / DEFAULT_OUTPUT_NAME

    comp = slugify(str(competition.get("competition_name", "competition")))
    season = slugify(str(competition.get("season_name", "season")))
    return ROOT / "data" / "samples" / f"{comp}_{season}_{matchweek_label(matchweeks)}.csv"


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
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def build_manifest_rows(
    matches: list[dict],
    competition: dict,
    matchweeks: list[int],
    bronze_dir: Path,
    source_commit: str,
) -> list[dict]:
    available_weeks = {m.get("match_week") for m in matches}
    missing_weeks = [week for week in matchweeks if week not in available_weeks]
    if missing_weeks:
        raise ValueError(f"Requested matchweeks not found in matches file: {missing_weeks}")

    selected = [m for m in matches if m.get("match_week") in set(matchweeks)]
    selected.sort(
        key=lambda m: (m.get("match_week"), m.get("match_date"), m.get("kick_off"), m.get("match_id"))
    )

    match_ids = [m.get("match_id") for m in selected]
    if len(match_ids) != len(set(match_ids)):
        duplicates = sorted({mid for mid in match_ids if match_ids.count(mid) > 1})
        raise ValueError(f"Duplicate match_id values found in selection: {duplicates}")

    rows: list[dict] = []
    missing: list[str] = []
    for match in selected:
        match_id = match["match_id"]
        match_path = (
            bronze_dir / "matches" / str(competition["competition_id"]) / f"{competition['season_id']}.json"
        )
        events_path = bronze_dir / "events" / f"{match_id}.json"
        lineups_path = bronze_dir / "lineups" / f"{match_id}.json"
        events_available = events_path.exists()
        lineups_available = lineups_path.exists()
        if not events_available:
            missing.append(relative_path(events_path, ROOT))
        if not lineups_available:
            missing.append(relative_path(lineups_path, ROOT))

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


def validate_team_appearances(rows: list[dict], expected_teams: int, expected_matches_per_team: int) -> None:
    counts: dict[str, int] = {}
    for row in rows:
        for key in ("home_team_name", "away_team_name"):
            name = str(row.get(key))
            counts[name] = counts.get(name, 0) + 1
    if len(counts) != expected_teams or any(v != expected_matches_per_team for v in counts.values()):
        raise ValueError(
            "Unexpected team appearance distribution: "
            f"teams={len(counts)}, expected_teams={expected_teams}, "
            f"expected_matches_per_team={expected_matches_per_team}"
        )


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
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output CSV path. If omitted, a name is generated from the selection.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bronze_dir = args.bronze_dir.resolve()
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
    if not source_commit:
        raise ValueError(f"Missing or empty source commit file: {commit_path}")

    rows = build_manifest_rows(matches, competition, matchweeks, bronze_dir, source_commit)
    if (
        args.competition_id == DEFAULT_COMPETITION_ID
        and args.season_id == DEFAULT_SEASON_ID
        and matchweeks == parse_matchweeks(DEFAULT_MATCHWEEKS)
    ):
        validate_team_appearances(rows, expected_teams=20, expected_matches_per_team=2)

    output_path = args.output if args.output else default_output_path(competition, matchweeks)
    if not output_path.is_absolute():
        output_path = (ROOT / output_path).resolve()
    write_manifest(rows, output_path)

    print("Sample manifest created.")
    print(f"Output: {output_path}")
    print(summarize(rows, matchweeks))
    print(f"Source commit: {source_commit}")


if __name__ == "__main__":
    main()
