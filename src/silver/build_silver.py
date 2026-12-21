"""Constructor de la capa Silver desde la línea de comandos.

Fase actual: las cinco tablas estructurales (competitions, matches, teams,
players y lineups) y las dos tablas derivadas de los eventos (events y
player_minutes). El CLI se guía por el manifiesto, de modo que el mismo comando
escala a muestras mayores sin cambios de código.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import pyarrow

from .events import build_event_records, build_events_table
from .io import (
    DEFAULT_BRONZE_DIR,
    DEFAULT_MANIFEST,
    ROOT,
    extract_starting_xi,
    load_competitions,
    load_events,
    load_lineups,
    load_matches,
    read_manifest,
)
from .participation import (
    build_match_periods,
    build_match_quality,
    build_participation_events,
    build_player_minutes,
)
from .structural import build_structural_tables
from .validation import (
    summarize_event_tables,
    summarize_structural_tables,
    validate_event_tables,
    validate_participation_intervals,
    validate_player_minutes,
    validate_structural_tables,
)


def _relative_to_root(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _default_output_dir(manifest_path: Path) -> Path:
    return ROOT / "data" / "silver" / manifest_path.stem


def _match_timing(match_periods: pd.DataFrame) -> list[dict[str, Any]]:
    """Resume el reloj de partido reconstruido para los metadatos de la ejecución."""
    quality = build_match_quality(match_periods)
    durations = (
        match_periods.groupby("match_id")["duration_seconds_clean"].sum() / 60
    )
    return [
        {
            "match_id": int(row.match_id),
            "periods": int(row.period_count),
            "duration_minutes": round(float(durations[row.match_id]), 3),
            "late_video_start": bool(row.late_video_start),
            "early_video_end": bool(row.early_video_end),
            "duration_anomaly": bool(row.duration_anomaly),
            "duration_corrected": bool(row.duration_corrected),
        }
        for row in quality.itertuples(index=False)
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the Silver core tables from a sampling manifest."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST,
        help="Sampling manifest CSV. Defaults to the LaLiga pilot manifest.",
    )
    parser.add_argument(
        "--bronze-dir",
        type=Path,
        default=DEFAULT_BRONZE_DIR,
        help="Bronze StatsBomb directory.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Output directory. Defaults to data/silver/<manifest stem>.",
    )
    return parser.parse_args()


def build(
    manifest_path: str | Path = DEFAULT_MANIFEST,
    bronze_dir: str | Path = DEFAULT_BRONZE_DIR,
    output_dir: str | Path | None = None,
) -> dict[str, Any]:
    """Construye y guarda las tablas principales y devuelve los metadatos de la ejecución."""
    manifest_path = Path(manifest_path).resolve()
    bronze_dir = Path(bronze_dir).resolve()
    output_path = Path(output_dir) if output_dir is not None else _default_output_dir(manifest_path)
    output_path = output_path if output_path.is_absolute() else ROOT / output_path

    manifest = read_manifest(manifest_path)
    competitions = load_competitions(bronze_dir)
    matches = load_matches(manifest, bronze_dir)
    raw_lineups = load_lineups(manifest)
    raw_events = load_events(manifest)
    starting_xi = extract_starting_xi(raw_events)

    tables = build_structural_tables(
        manifest=manifest,
        competitions=competitions,
        matches=matches,
        lineups=raw_lineups,
        starting_xi=starting_xi,
    )

    period_frames: list[pd.DataFrame] = []
    participation_frames: list[pd.DataFrame] = []
    event_records: list[dict[str, Any]] = []
    for match_id in sorted(raw_events):
        match_events = raw_events[match_id]
        match_periods = build_match_periods(match_id, match_events)
        period_frames.append(match_periods)
        participation_frames.append(
            build_participation_events(match_id, match_events, match_periods)
        )
        event_records.extend(
            build_event_records(match_id, match_events, match_periods)
        )

    match_periods = pd.concat(period_frames, ignore_index=True)
    participation = pd.concat(participation_frames, ignore_index=True)

    tables["events"] = build_events_table(event_records)

    (
        tables["player_minutes"],
        tables["participation_intervals"],
        corrections,
    ) = build_player_minutes(
        lineups=tables["lineups"],
        raw_lineups=raw_lineups,
        participation=participation,
        events=tables["events"],
        match_periods=match_periods,
    )

    checks = (
        validate_structural_tables(tables)
        + validate_event_tables(tables)
        + validate_player_minutes(tables)
        + validate_participation_intervals(tables)
    )
    summary = {
        **summarize_structural_tables(tables),
        **summarize_event_tables(tables),
    }

    output_path.mkdir(parents=True, exist_ok=True)
    for table_name, frame in tables.items():
        frame.to_parquet(output_path / f"{table_name}.parquet", index=False)

    run_info = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "layer": "silver",
        "stage": "core",
        "manifest": _relative_to_root(manifest_path),
        "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
        "bronze_dir": _relative_to_root(bronze_dir),
        "match_ids": sorted(int(match_id) for match_id in manifest["match_id"].unique()),
        "source_commits": sorted(
            {str(value) for value in manifest["source_commit"].dropna().unique()}
        ),
        "tables": {
            table_name: {
                "rows": int(len(frame)),
                "columns": list(frame.columns),
            }
            for table_name, frame in tables.items()
        },
        "match_timing": _match_timing(match_periods),
        "participation_corrections": corrections,
        "summary": summary,
        "validations": checks,
        "versions": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "pyarrow": pyarrow.__version__,
        },
    }
    (output_path / "run_info.json").write_text(
        json.dumps(run_info, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    return {"output_dir": output_path, "tables": tables, "run_info": run_info}


def main() -> None:
    args = parse_args()
    result = build(
        manifest_path=args.manifest,
        bronze_dir=args.bronze_dir,
        output_dir=args.output_dir,
    )

    output_dir = result["output_dir"]
    run_info = result["run_info"]
    print("Silver core tables created.")
    print(f"Output: {output_dir}")
    print(f"Manifest: {run_info['manifest']}")
    print(f"Matches: {len(run_info['match_ids'])} | source commits: {run_info['source_commits']}")
    for table_name, table_info in run_info["tables"].items():
        print(f"  {table_name}: {table_info['rows']} rows x {len(table_info['columns'])} columns")
    print(
        "Starters: "
        f"{run_info['summary']['starters']} "
        f"({run_info['summary']['starters_per_team_min']}–"
        f"{run_info['summary']['starters_per_team_max']} per team)"
    )
    print(
        "Events: "
        f"{run_info['summary']['events']} "
        f"({run_info['summary']['event_types']} types)"
    )
    print(
        "Minutes: "
        f"{run_info['summary']['players_with_minutes']} players, "
        f"{run_info['summary']['players_without_minutes']} without minutes, "
        f"{run_info['summary']['invalid_sequences']} invalid sequences, "
        f"{run_info['summary']['corrected_sequences']} corrected"
    )
    print(f"Participation corrections: {len(run_info['participation_corrections'])}")
    print(f"Validations passed: {len(run_info['validations'])}")


if __name__ == "__main__":
    main()
