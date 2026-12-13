"""Selecciona una muestra reproducible de partidos de StatsBomb y genera un manifiesto.

Los partidos pueden seleccionarse por identificadores explícitos o por rangos de
jornadas. Si no se indica ninguna selección, el script utiliza por defecto el
partido piloto 3825565 de LaLiga 2015/2016. Lee los metadatos de Bronze
(competiciones y partidos) sin cargar los JSON de eventos ni de alineaciones,
comprueba que existen los archivos necesarios de cada partido y escribe un
manifiesto CSV con rutas relativas y campos de trazabilidad.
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
DEFAULT_COMPETITION_ID = 11
DEFAULT_SEASON_ID = 27
DEFAULT_PILOT_MATCH_ID = 3825565
DEFAULT_OUTPUT_NAME = "laliga_2015_2016_3825565.csv"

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
    """Interpreta una selección de jornadas como '1-2' o '1,2,5-6'."""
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


def parse_match_ids(value: str) -> list[int]:
    """Interpreta una lista de identificadores de partido separados por comas, como '3825565,3825564'."""
    match_ids: list[int] = []
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            match_id = int(part)
        except ValueError as exc:
            raise ValueError(f"Invalid match id: {part}") from exc
        if match_id <= 0:
            raise ValueError(f"Match id must be positive: {match_id}")
        match_ids.append(match_id)
    if not match_ids:
        raise ValueError("At least one match id must be provided")
    duplicates = sorted({match_id for match_id in match_ids if match_ids.count(match_id) > 1})
    if duplicates:
        raise ValueError(f"Duplicate match id values: {duplicates}")
    return match_ids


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


def default_output_path(
    competition: dict,
    matchweeks: list[int] | None,
    match_ids: list[int] | None,
) -> Path:
    if (
        competition.get("competition_id") == DEFAULT_COMPETITION_ID
        and competition.get("season_id") == DEFAULT_SEASON_ID
        and match_ids == [DEFAULT_PILOT_MATCH_ID]
    ):
        return ROOT / "data" / "samples" / DEFAULT_OUTPUT_NAME

    comp = slugify(str(competition.get("competition_name", "competition")))
    season = slugify(str(competition.get("season_name", "season")))
    if matchweeks is not None:
        return ROOT / "data" / "samples" / f"{comp}_{season}_{matchweek_label(matchweeks)}.csv"
    if match_ids is None:
        raise ValueError("Either matchweeks or match_ids must be provided")
    if len(match_ids) == 1:
        return ROOT / "data" / "samples" / f"{comp}_{season}_{match_ids[0]}.csv"
    ids_label = "_".join(str(match_id) for match_id in sorted(match_ids))
    return ROOT / "data" / "samples" / f"{comp}_{season}_matches_{ids_label}.csv"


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
    matchweeks: list[int] | None,
    match_ids: list[int] | None,
    bronze_dir: Path,
    source_commit: str,
) -> list[dict]:
    if matchweeks is not None:
        available_weeks = {m.get("match_week") for m in matches}
        missing_weeks = [week for week in matchweeks if week not in available_weeks]
        if missing_weeks:
            raise ValueError(f"Requested matchweeks not found in matches file: {missing_weeks}")
        selected = [m for m in matches if m.get("match_week") in set(matchweeks)]
    elif match_ids is not None:
        available_ids = {m.get("match_id") for m in matches}
        missing_ids = [match_id for match_id in match_ids if match_id not in available_ids]
        if missing_ids:
            raise ValueError(f"Requested match ids not found in matches file: {missing_ids}")
        requested_ids = set(match_ids)
        selected = [m for m in matches if m.get("match_id") in requested_ids]
    else:
        raise ValueError("Either matchweeks or match_ids must be provided")

    selected.sort(
        key=lambda m: (m.get("match_week"), m.get("match_date"), m.get("kick_off"), m.get("match_id"))
    )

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
        raise ValueError("No matches found for the requested competition/season/selection")

    return rows


def write_manifest(rows: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def season_team_count(matches: list[dict]) -> int:
    teams: set[int] = set()
    for match in matches:
        home_id = match.get("home_team", {}).get("home_team_id")
        away_id = match.get("away_team", {}).get("away_team_id")
        if home_id is not None:
            teams.add(home_id)
        if away_id is not None:
            teams.add(away_id)
    return len(teams)


def validate_selection_integrity(rows: list[dict]) -> None:
    match_ids = [row["match_id"] for row in rows]
    duplicate_ids = sorted({match_id for match_id in match_ids if match_ids.count(match_id) > 1})
    if duplicate_ids:
        raise ValueError(f"Duplicate match_id values found in selection: {duplicate_ids}")

    seen: set[tuple[int, int]] = set()
    for row in rows:
        home_id = row["home_team_id"]
        away_id = row["away_team_id"]
        if home_id is None or away_id is None:
            raise ValueError(f"Missing team id in match {row['match_id']}")
        if home_id == away_id:
            raise ValueError(f"Home and away teams are the same in match {row['match_id']}")
        for team_id in (home_id, away_id):
            key = (row["match_week"], team_id)
            if key in seen:
                raise ValueError(
                    f"Team {team_id} appears more than once in matchweek {row['match_week']}"
                )
            seen.add(key)


def validate_team_appearances(rows: list[dict], expected_teams: int, expected_matches_per_team: int) -> None:
    counts: dict[int, int] = {}
    for row in rows:
        for key in ("home_team_id", "away_team_id"):
            team_id = row.get(key)
            counts[team_id] = counts.get(team_id, 0) + 1
    if len(counts) != expected_teams or any(v != expected_matches_per_team for v in counts.values()):
        raise ValueError(
            "Unexpected team appearance distribution: "
            f"teams={len(counts)}, expected_teams={expected_teams}, "
            f"expected_matches_per_team={expected_matches_per_team}"
        )


def summarize(rows: list[dict]) -> str:
    weeks = sorted({row["match_week"] for row in rows})
    dates = [row["match_date"] for row in rows]
    match_ids = [row["match_id"] for row in rows]
    if len(match_ids) <= 3:
        ids_label = ",".join(str(match_id) for match_id in match_ids)
    else:
        ids_label = f"{len(match_ids)} matches"
    return (
        f"matches={len(rows)} | match_ids={ids_label} | matchweeks={weeks} | "
        f"date_range={min(dates)}..{max(dates)} | "
        f"events_available={all(r['events_available'] for r in rows)} | "
        f"lineups_available={all(r['lineups_available'] for r in rows)}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bronze-dir", type=Path, default=DEFAULT_BRONZE_DIR)
    parser.add_argument("--competition-id", type=int, default=DEFAULT_COMPETITION_ID)
    parser.add_argument("--season-id", type=int, default=DEFAULT_SEASON_ID)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument(
        "--matchweeks",
        default=None,
        help="Matchweeks to include, e.g. '1-2' or '1,2,5-6'",
    )
    selection.add_argument(
        "--match-id",
        default=None,
        help="Match IDs to include, comma-separated, e.g. '3825565' or '3825565,3825564'",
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
    matchweeks = parse_matchweeks(args.matchweeks) if args.matchweeks is not None else None
    match_ids = parse_match_ids(args.match_id) if args.match_id is not None else None

    if matchweeks is None and match_ids is None:
        if (args.competition_id, args.season_id) == (DEFAULT_COMPETITION_ID, DEFAULT_SEASON_ID):
            match_ids = [DEFAULT_PILOT_MATCH_ID]
        else:
            raise ValueError("No match selection provided: use --match-id or --matchweeks")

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

    rows = build_manifest_rows(
        matches,
        competition,
        matchweeks,
        match_ids,
        bronze_dir,
        source_commit,
    )
    validate_selection_integrity(rows)
    if matchweeks is not None:
        validate_team_appearances(
            rows,
            expected_teams=season_team_count(matches),
            expected_matches_per_team=len(matchweeks),
        )

    output_path = (
        args.output if args.output else default_output_path(competition, matchweeks, match_ids)
    )
    if not output_path.is_absolute():
        output_path = (ROOT / output_path).resolve()
    write_manifest(rows, output_path)

    print("Sample manifest created.")
    print(f"Output: {output_path}")
    print(summarize(rows))
    print(f"Source commit: {source_commit}")


if __name__ == "__main__":
    main()
