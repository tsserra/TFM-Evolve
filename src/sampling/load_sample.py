"""Carga en DataFrames de pandas los datos de StatsBomb referenciados por un manifiesto de muestra."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
REQUIRED_COLUMNS = {"match_id", "match_path", "events_path", "lineups_path"}


def _read_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _resolve_path(path_value: str) -> Path:
    path = Path(path_value)
    return path if path.is_absolute() else ROOT / path


def load_sample(manifest_path: str | Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Carga los partidos, eventos y alineaciones referenciados por un manifiesto de muestra.

    Devuelve:
        Tupla (matches_df, events_df, lineups_df) relacionada por match_id.
    """
    manifest_path = Path(manifest_path)
    with manifest_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        raise ValueError(f"Manifest is empty: {manifest_path}")

    missing_columns = REQUIRED_COLUMNS - set(rows[0].keys())
    if missing_columns:
        raise ValueError(f"Manifest missing required columns: {sorted(missing_columns)}")

    match_ids = {int(row["match_id"]) for row in rows}

    match_frames: list[pd.DataFrame] = []
    for match_path in sorted({row["match_path"] for row in rows}):
        matches = _read_json(_resolve_path(match_path))
        selected = [match for match in matches if match.get("match_id") in match_ids]
        if selected:
            match_frames.append(pd.json_normalize(selected))
    matches_df = pd.concat(match_frames, ignore_index=True) if match_frames else pd.DataFrame()
    if "match_id" in matches_df.columns:
        matches_df = matches_df.drop_duplicates(subset=["match_id"]).reset_index(drop=True)

    event_frames: list[pd.DataFrame] = []
    lineup_frames: list[pd.DataFrame] = []
    for row in rows:
        match_id = int(row["match_id"])

        events = _read_json(_resolve_path(row["events_path"]))
        events_df_part = pd.json_normalize(events)
        events_df_part["match_id"] = match_id
        event_frames.append(events_df_part)

        lineups = _read_json(_resolve_path(row["lineups_path"]))
        for team in lineups:
            players_df = pd.json_normalize(team.get("lineup", []))
            players_df["match_id"] = match_id
            players_df["team_id"] = team.get("team_id")
            players_df["team_name"] = team.get("team_name")
            lineup_frames.append(players_df)

    events_df = pd.concat(event_frames, ignore_index=True) if event_frames else pd.DataFrame()
    lineups_df = pd.concat(lineup_frames, ignore_index=True) if lineup_frames else pd.DataFrame()

    return matches_df, events_df, lineups_df
