"""Constructores de las cinco tablas estructurales de Silver.

La capa estructural normaliza las entidades comunes a todos los partidos:
competiciones, partidos, equipos, jugadores y alineaciones. Todos los
constructores son funciones puras y reciben los datos ya cargados por
:mod:`src.silver.io`, lo que facilita probarlos y reutilizarlos con manifiestos
mayores.
"""

from __future__ import annotations

from typing import Any, Iterable

import pandas as pd

COMPETITION_COLUMNS = [
    "competition_id",
    "season_id",
    "competition_name",
    "season_name",
    "country_name",
    "competition_gender",
    "competition_youth",
    "competition_international",
    "match_available",
    "match_available_360",
    "match_updated",
    "match_updated_360",
]

MATCH_COLUMNS = [
    "match_id",
    "competition_id",
    "season_id",
    "match_week",
    "match_date",
    "kick_off",
    "home_team_id",
    "away_team_id",
    "home_score",
    "away_score",
    "match_status",
    "match_status_360",
    "competition_stage_id",
    "competition_stage_name",
    "stadium_id",
    "stadium_name",
    "stadium_country_id",
    "stadium_country_name",
    "referee_id",
    "referee_name",
    "referee_country_id",
    "referee_country_name",
    "data_version",
    "source_commit",
]

TEAM_COLUMNS = [
    "team_id",
    "team_name",
    "team_gender",
    "country_id",
    "country_name",
]

PLAYER_COLUMNS = [
    "player_id",
    "player_name",
    "player_nickname",
    "country_id",
    "country_name",
]

LINEUP_COLUMNS = [
    "match_id",
    "team_id",
    "player_id",
    "jersey_number",
    "is_starter",
    "position_interval_count",
]


def _text(value: Any) -> Any:
    if value is None:
        return pd.NA
    if isinstance(value, str) and not value.strip():
        return pd.NA
    return value


def _finalize(
    records: Iterable[dict[str, Any]],
    columns: list[str],
    *,
    int_columns: tuple[str, ...] = (),
    nullable_int_columns: tuple[str, ...] = (),
    bool_columns: tuple[str, ...] = (),
    nullable_bool_columns: tuple[str, ...] = (),
    date_columns: tuple[str, ...] = (),
) -> pd.DataFrame:
    """Construye un DataFrame con un orden de columnas explícito y tipos estables."""
    frame = pd.DataFrame.from_records(list(records), columns=columns)

    for column in int_columns:
        frame[column] = frame[column].astype("int64")
    for column in nullable_int_columns:
        frame[column] = frame[column].astype("Int64")
    for column in bool_columns:
        frame[column] = frame[column].astype(bool)
    for column in nullable_bool_columns:
        frame[column] = frame[column].astype("boolean")
    for column in date_columns:
        frame[column] = pd.to_datetime(frame[column], format="%Y-%m-%d", errors="raise").dt.date

    text_columns = [column for column in columns if column not in set(
        int_columns
        + nullable_int_columns
        + bool_columns
        + nullable_bool_columns
        + date_columns
    )]
    for column in text_columns:
        frame[column] = frame[column].astype("string")

    return frame


def _nested(record: dict[str, Any], *keys: str) -> Any:
    value: Any = record
    for key in keys:
        if not isinstance(value, dict):
            return None
        value = value.get(key)
    return value


def _merge_attribute(store: dict[str, Any], entity: str, field: str, value: Any) -> None:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return
    current = store.get(field)
    if current is not None and current != value:
        raise ValueError(
            f"Conflicting {field!r} for {entity}: {current!r} != {value!r}"
        )
    store[field] = value


def build_competitions(
    manifest: pd.DataFrame,
    competitions: list[dict[str, Any]],
) -> pd.DataFrame:
    """Construye la tabla de competiciones a partir del catálogo de competiciones de Bronze."""
    catalogue = {
        (competition.get("competition_id"), competition.get("season_id")): competition
        for competition in competitions
    }

    requested = manifest[
        ["competition_id", "season_id", "competition_name", "season_name"]
    ].drop_duplicates()
    records: list[dict[str, Any]] = []

    for row in requested.itertuples(index=False):
        key = (int(row.competition_id), int(row.season_id))
        competition = catalogue.get(key)
        if competition is None:
            raise ValueError(f"Competition/season not found in Bronze catalogue: {key}")

        if competition.get("competition_name") != row.competition_name:
            raise ValueError(
                "Competition name mismatch between manifest and Bronze catalogue: "
                f"{row.competition_name!r} != {competition.get('competition_name')!r}"
            )
        if competition.get("season_name") != row.season_name:
            raise ValueError(
                "Season name mismatch between manifest and Bronze catalogue: "
                f"{row.season_name!r} != {competition.get('season_name')!r}"
            )

        records.append(
            {
                "competition_id": key[0],
                "season_id": key[1],
                "competition_name": _text(competition.get("competition_name")),
                "season_name": _text(competition.get("season_name")),
                "country_name": _text(competition.get("country_name")),
                "competition_gender": _text(competition.get("competition_gender")),
                "competition_youth": competition.get("competition_youth"),
                "competition_international": competition.get("competition_international"),
                "match_available": _text(competition.get("match_available")),
                "match_available_360": _text(competition.get("match_available_360")),
                "match_updated": _text(competition.get("match_updated")),
                "match_updated_360": _text(competition.get("match_updated_360")),
            }
        )

    records.sort(key=lambda record: (record["competition_id"], record["season_id"]))
    return _finalize(
        records,
        COMPETITION_COLUMNS,
        int_columns=("competition_id", "season_id"),
        nullable_bool_columns=("competition_youth", "competition_international"),
    )


def build_matches(
    manifest: pd.DataFrame,
    matches: dict[int, dict[str, Any]],
) -> pd.DataFrame:
    """Construye la tabla de partidos y contrasta el manifiesto con Bronze."""
    records: list[dict[str, Any]] = []

    for row in manifest.itertuples(index=False):
        match = matches[int(row.match_id)]

        home_team = match.get("home_team", {})
        away_team = match.get("away_team", {})
        cross_checks = {
            "match_week": (row.match_week, match.get("match_week")),
            "match_date": (row.match_date, match.get("match_date")),
            "home_team_id": (row.home_team_id, home_team.get("home_team_id")),
            "away_team_id": (row.away_team_id, away_team.get("away_team_id")),
            "home_score": (row.home_score, match.get("home_score")),
            "away_score": (row.away_score, match.get("away_score")),
            "competition_id": (
                row.competition_id,
                _nested(match, "competition", "competition_id"),
            ),
            "season_id": (row.season_id, _nested(match, "season", "season_id")),
        }
        for field, (manifest_value, bronze_value) in cross_checks.items():
            if manifest_value != bronze_value:
                raise ValueError(
                    f"Manifest/Bronze mismatch for match {row.match_id} field {field}: "
                    f"{manifest_value!r} != {bronze_value!r}"
                )

        records.append(
            {
                "match_id": int(row.match_id),
                "competition_id": int(row.competition_id),
                "season_id": int(row.season_id),
                "match_week": int(match["match_week"]),
                "match_date": match["match_date"],
                "kick_off": _text(match.get("kick_off")),
                "home_team_id": int(row.home_team_id),
                "away_team_id": int(row.away_team_id),
                "home_score": int(row.home_score),
                "away_score": int(row.away_score),
                "match_status": _text(match.get("match_status")),
                "match_status_360": _text(match.get("match_status_360")),
                "competition_stage_id": _nested(match, "competition_stage", "id"),
                "competition_stage_name": _text(
                    _nested(match, "competition_stage", "name")
                ),
                "stadium_id": _nested(match, "stadium", "id"),
                "stadium_name": _text(_nested(match, "stadium", "name")),
                "stadium_country_id": _nested(match, "stadium", "country", "id"),
                "stadium_country_name": _text(
                    _nested(match, "stadium", "country", "name")
                ),
                "referee_id": _nested(match, "referee", "id"),
                "referee_name": _text(_nested(match, "referee", "name")),
                "referee_country_id": _nested(match, "referee", "country", "id"),
                "referee_country_name": _text(
                    _nested(match, "referee", "country", "name")
                ),
                "data_version": _text(_nested(match, "metadata", "data_version")),
                "source_commit": _text(row.source_commit),
            }
        )

    records.sort(key=lambda record: (record["match_date"], record["match_id"]))
    return _finalize(
        records,
        MATCH_COLUMNS,
        int_columns=(
            "match_id",
            "competition_id",
            "season_id",
            "match_week",
            "home_team_id",
            "away_team_id",
            "home_score",
            "away_score",
        ),
        nullable_int_columns=(
            "competition_stage_id",
            "stadium_id",
            "stadium_country_id",
            "referee_id",
            "referee_country_id",
        ),
        date_columns=("match_date",),
    )


def build_teams(
    manifest: pd.DataFrame,
    matches: dict[int, dict[str, Any]],
) -> pd.DataFrame:
    """Construye la tabla de equipos a partir de los metadatos de los partidos."""
    teams: dict[int, dict[str, Any]] = {}

    for match_id in manifest["match_id"].tolist():
        match = matches[int(match_id)]
        for side in ("home_team", "away_team"):
            team_id = match.get(side, {}).get(f"{side}_id")
            if team_id is None:
                raise ValueError(f"Missing {side} team id in match {match_id}")

            store = teams.setdefault(
                int(team_id),
                {
                    "team_id": int(team_id),
                    "team_name": None,
                    "team_gender": None,
                    "country_id": None,
                    "country_name": None,
                },
            )
            _merge_attribute(store, f"team {team_id}", "team_name", match[side].get(f"{side}_name"))
            _merge_attribute(
                store,
                f"team {team_id}",
                "team_gender",
                match[side].get(f"{side}_gender"),
            )
            _merge_attribute(
                store,
                f"team {team_id}",
                "country_id",
                _nested(match[side], "country", "id"),
            )
            _merge_attribute(
                store,
                f"team {team_id}",
                "country_name",
                _nested(match[side], "country", "name"),
            )

    records = [teams[team_id] for team_id in sorted(teams)]
    return _finalize(
        records,
        TEAM_COLUMNS,
        int_columns=("team_id",),
        nullable_int_columns=("country_id",),
    )


def build_players(lineups: dict[int, list[dict[str, Any]]]) -> pd.DataFrame:
    """Construye la tabla de jugadores a partir de todos los jugadores de las alineaciones."""
    players: dict[int, dict[str, Any]] = {}

    for match_id in sorted(lineups):
        for team in lineups[match_id]:
            for player in team.get("lineup", []):
                player_id = player.get("player_id")
                player_name = player.get("player_name")
                if player_id is None or not player_name:
                    raise ValueError(
                        f"Invalid player record in match {match_id}: "
                        f"id={player_id!r}, name={player_name!r}"
                    )

                store = players.setdefault(
                    int(player_id),
                    {
                        "player_id": int(player_id),
                        "player_name": None,
                        "player_nickname": None,
                        "country_id": None,
                        "country_name": None,
                    },
                )
                _merge_attribute(store, f"player {player_id}", "player_name", player_name)
                if not store["player_nickname"] and player.get("player_nickname"):
                    store["player_nickname"] = player.get("player_nickname")
                _merge_attribute(
                    store,
                    f"player {player_id}",
                    "country_id",
                    _nested(player, "country", "id"),
                )
                _merge_attribute(
                    store,
                    f"player {player_id}",
                    "country_name",
                    _nested(player, "country", "name"),
                )

    records = []
    for player_id in sorted(players):
        record = players[player_id]
        record["player_nickname"] = _text(record["player_nickname"])
        records.append(record)

    return _finalize(
        records,
        PLAYER_COLUMNS,
        int_columns=("player_id",),
        nullable_int_columns=("country_id",),
    )


def build_lineups(
    lineups: dict[int, list[dict[str, Any]]],
    starting_xi: pd.DataFrame,
) -> pd.DataFrame:
    """Construye la tabla de alineaciones y marca a los jugadores del once inicial."""
    starters = {
        (int(row.match_id), int(row.team_id), int(row.player_id)): row
        for row in starting_xi.itertuples(index=False)
    }

    records: list[dict[str, Any]] = []
    lineup_keys: set[tuple[int, int, int]] = set()

    for match_id in sorted(lineups):
        for team in lineups[match_id]:
            team_id = team.get("team_id")
            if team_id is None:
                raise ValueError(f"Missing team_id in lineups for match {match_id}")

            for player in team.get("lineup", []):
                player_id = player.get("player_id")
                if player_id is None:
                    raise ValueError(f"Missing player_id in match {match_id} team {team_id}")

                key = (int(match_id), int(team_id), int(player_id))
                if key in lineup_keys:
                    raise ValueError(f"Duplicate lineup key: {key}")
                lineup_keys.add(key)

                starter = starters.get(key)
                jersey_number = player.get("jersey_number")
                if starter is not None:
                    starter_jersey = starter.jersey_number
                    if (
                        jersey_number is not None
                        and pd.notna(starter_jersey)
                        and int(jersey_number) != int(starter_jersey)
                    ):
                        raise ValueError(
                            "Jersey mismatch between lineup and Starting XI for "
                            f"{key}: {jersey_number} != {starter_jersey}"
                        )
                    if jersey_number is None and pd.notna(starter_jersey):
                        jersey_number = starter_jersey

                records.append(
                    {
                        "match_id": key[0],
                        "team_id": key[1],
                        "player_id": key[2],
                        "jersey_number": jersey_number,
                        "is_starter": starter is not None,
                        "position_interval_count": len(player.get("positions") or []),
                    }
                )

    missing_starters = sorted(set(starters) - lineup_keys)
    if missing_starters:
        raise ValueError(
            "Starting XI players missing from lineups: "
            f"{missing_starters[:10]} (total {len(missing_starters)})"
        )

    records.sort(key=lambda record: (record["match_id"], record["team_id"], record["player_id"]))
    return _finalize(
        records,
        LINEUP_COLUMNS,
        int_columns=("match_id", "team_id", "player_id", "position_interval_count"),
        nullable_int_columns=("jersey_number",),
        bool_columns=("is_starter",),
    )


def build_structural_tables(
    manifest: pd.DataFrame,
    competitions: list[dict[str, Any]],
    matches: dict[int, dict[str, Any]],
    lineups: dict[int, list[dict[str, Any]]],
    starting_xi: pd.DataFrame,
) -> dict[str, pd.DataFrame]:
    """Construye la capa estructural completa como un diccionario de nombre de tabla a DataFrame."""
    return {
        "competitions": build_competitions(manifest, competitions),
        "matches": build_matches(manifest, matches),
        "teams": build_teams(manifest, matches),
        "players": build_players(lineups),
        "lineups": build_lineups(lineups, starting_xi),
    }
