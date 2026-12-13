"""Funciones de lectura de la capa Silver.

El pipeline Silver se guía por un manifiesto de muestreo. Este módulo centraliza
la lectura del manifiesto y de los JSON de Bronze referenciados, de modo que
todos los constructores reciben las mismas entradas validadas.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = ROOT / "data" / "samples" / "laliga_2015_2016_3825565.csv"
DEFAULT_BRONZE_DIR = ROOT / "data" / "bronze" / "statsbomb"

REQUIRED_MANIFEST_COLUMNS = {
    "competition_id",
    "competition_name",
    "season_id",
    "season_name",
    "match_id",
    "match_week",
    "match_date",
    "home_team_id",
    "away_team_id",
    "home_score",
    "away_score",
    "source_commit",
    "match_path",
    "events_path",
    "lineups_path",
}

INTEGER_MANIFEST_COLUMNS = (
    "competition_id",
    "season_id",
    "match_week",
    "match_id",
    "home_team_id",
    "away_team_id",
    "home_score",
    "away_score",
)

BOOLEAN_MANIFEST_COLUMNS = ("events_available", "lineups_available")


def resolve_project_path(path_value: str | Path) -> Path:
    """Resuelve una ruta del manifiesto relativa a la raíz del repositorio."""
    path = Path(path_value)
    return path if path.is_absolute() else ROOT / path


def read_manifest(manifest_path: str | Path = DEFAULT_MANIFEST) -> pd.DataFrame:
    """Lee un manifiesto de muestreo y comprueba sus tipos."""
    path = Path(manifest_path)
    manifest = pd.read_csv(path, dtype=str)
    if manifest.empty:
        raise ValueError(f"Manifest is empty: {path}")

    missing = REQUIRED_MANIFEST_COLUMNS - set(manifest.columns)
    if missing:
        raise ValueError(f"Manifest missing required columns: {sorted(missing)}")

    for column in INTEGER_MANIFEST_COLUMNS:
        manifest[column] = pd.to_numeric(manifest[column], errors="raise").astype("int64")

    for column in BOOLEAN_MANIFEST_COLUMNS:
        if column in manifest.columns:
            manifest[column] = (
                manifest[column].str.strip().str.lower().map({"true": True, "false": False})
            )
            if manifest[column].isna().any():
                raise ValueError(f"Manifest column {column!r} must contain only true/false")

    if manifest["match_id"].duplicated().any():
        duplicates = manifest.loc[manifest["match_id"].duplicated(), "match_id"].tolist()
        raise ValueError(f"Duplicate match_id values in manifest: {duplicates}")

    return manifest


def load_competitions(bronze_dir: str | Path = DEFAULT_BRONZE_DIR) -> list[dict[str, Any]]:
    """Carga el catálogo de competiciones de Bronze."""
    path = Path(bronze_dir) / "competitions.json"
    with path.open(encoding="utf-8") as handle:
        competitions = json.load(handle)
    if not isinstance(competitions, list):
        raise ValueError(f"competitions.json must contain a list: {path}")
    return competitions


def load_matches(
    manifest: pd.DataFrame,
    bronze_dir: str | Path = DEFAULT_BRONZE_DIR,
) -> dict[int, dict[str, Any]]:
    """Carga los metadatos de los partidos del manifiesto, indexados por match_id."""
    requested_ids = set(manifest["match_id"].tolist())
    matches: dict[int, dict[str, Any]] = {}

    for match_path in sorted(manifest["match_path"].unique()):
        path = resolve_project_path(match_path)
        with path.open(encoding="utf-8") as handle:
            records = json.load(handle)
        if not isinstance(records, list):
            raise ValueError(f"Matches file must contain a list: {path}")

        for record in records:
            match_id = record.get("match_id")
            if match_id in requested_ids:
                if match_id in matches:
                    raise ValueError(f"Duplicate match metadata for match_id={match_id}")
                matches[match_id] = record

    missing = requested_ids - set(matches)
    if missing:
        raise ValueError(f"Match metadata not found for match_id values: {sorted(missing)}")

    return matches


def load_lineups(manifest: pd.DataFrame) -> dict[int, list[dict[str, Any]]]:
    """Carga los archivos de alineaciones del manifiesto, indexados por match_id."""
    lineups: dict[int, list[dict[str, Any]]] = {}
    for row in manifest.itertuples(index=False):
        path = resolve_project_path(row.lineups_path)
        with path.open(encoding="utf-8") as handle:
            records = json.load(handle)
        if not isinstance(records, list):
            raise ValueError(f"Lineups file must contain a list: {path}")
        lineups[int(row.match_id)] = records
    return lineups


def load_events(
    manifest: pd.DataFrame,
) -> dict[int, list[dict[str, Any]]]:
    """Carga las listas completas de eventos del manifiesto, indexadas por match_id."""
    events: dict[int, list[dict[str, Any]]] = {}
    for row in manifest.itertuples(index=False):
        path = resolve_project_path(row.events_path)
        with path.open(encoding="utf-8") as handle:
            records = json.load(handle)
        if not isinstance(records, list):
            raise ValueError(f"Events file must contain a list: {path}")
        events[int(row.match_id)] = records
    return events


def extract_starting_xi(
    events: dict[int, list[dict[str, Any]]],
) -> pd.DataFrame:
    """Construye la tabla del once inicial a partir de eventos ya cargados.

    Devuelve una fila por titular con los metadatos de partido, equipo, jugador
    y posición. Los eventos se reciben ya cargados para que el pipeline lea cada
    JSON una sola vez.
    """
    records: list[dict[str, Any]] = []

    for match_id, match_events in events.items():
        for event in match_events:
            if event.get("type", {}).get("name") != "Starting XI":
                continue
            team = event.get("team", {})
            tactics = event.get("tactics", {})
            for player in tactics.get("lineup", []):
                records.append(
                    {
                        "match_id": int(match_id),
                        "team_id": team.get("id"),
                        "player_id": player.get("player", {}).get("id"),
                        "position_id": player.get("position", {}).get("id"),
                        "position_name": player.get("position", {}).get("name"),
                        "jersey_number": player.get("jersey_number"),
                        "formation": tactics.get("formation"),
                    }
                )

    if not records:
        raise ValueError("No Starting XI records found in the selected event files")

    starting_xi = pd.DataFrame.from_records(records)
    key_columns = ["match_id", "team_id", "player_id"]
    if starting_xi[key_columns].isna().any(axis=None):
        raise ValueError("Starting XI records contain null match/team/player identifiers")
    for column in ("match_id", "team_id", "player_id", "position_id", "jersey_number"):
        starting_xi[column] = starting_xi[column].astype("Int64")
    if starting_xi.duplicated(subset=key_columns).any():
        duplicated = starting_xi.loc[
            starting_xi.duplicated(subset=key_columns, keep=False), key_columns
        ]
        raise ValueError(
            "Duplicate Starting XI players: "
            f"{duplicated.drop_duplicates().head(5).to_dict('records')}"
        )
    return starting_xi


def load_starting_xi(
    manifest: pd.DataFrame,
    events: dict[int, list[dict[str, Any]]] | None = None,
) -> pd.DataFrame:
    """Carga la tabla del once inicial reutilizando los eventos si están disponibles."""
    if events is None:
        events = load_events(manifest)
    return extract_starting_xi(events)
