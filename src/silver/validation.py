"""Funciones de validación de la capa Silver.

Las comprobaciones son deliberadamente genéricas para poder reutilizarlas cuando
el pipeline se amplíe a más partidos y a las tablas de participación, acciones y
calidad.
"""

from __future__ import annotations

from typing import Iterable

import pandas as pd

from .events import NOMINAL_PERIOD_OFFSETS


def _key_tuples(frame: pd.DataFrame, columns: Iterable[str]) -> set[tuple]:
    columns = list(columns)
    return {tuple(row) for row in frame[columns].itertuples(index=False, name=None)}


def assert_unique_key(frame: pd.DataFrame, columns: list[str], table: str) -> str:
    """Lanza un error si las columnas clave contienen nulos o combinaciones duplicadas."""
    for column in columns:
        if frame[column].isna().any():
            raise ValueError(f"{table}: key column {column!r} contains null values")
    duplicated = frame.duplicated(subset=columns, keep=False)
    if duplicated.any():
        examples = frame.loc[duplicated, columns].head(5).to_dict("records")
        raise ValueError(f"{table}: duplicate primary key values, examples: {examples}")
    return f"{table}: primary key {tuple(columns)} is unique"


def assert_foreign_key(
    child: pd.DataFrame,
    child_columns: list[str],
    parent: pd.DataFrame,
    parent_columns: list[str],
    label: str,
) -> str:
    """Lanza un error si una combinación de claves de la tabla hija no existe en la tabla padre."""
    if child[child_columns].isna().any(axis=None):
        raise ValueError(f"{label}: foreign key columns contain null values")
    missing = _key_tuples(child, child_columns) - _key_tuples(parent, parent_columns)
    if missing:
        examples = sorted(missing)[:5]
        raise ValueError(f"{label}: unresolved foreign keys, examples: {examples}")
    return f"{label}: foreign key resolved"


def assert_no_nulls(frame: pd.DataFrame, columns: list[str], table: str) -> str:
    """Lanza un error si alguna de las columnas obligatorias contiene valores nulos."""
    for column in columns:
        if frame[column].isna().any():
            raise ValueError(f"{table}: required column {column!r} contains null values")
    return f"{table}: required columns are populated"


def validate_structural_tables(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Valida las claves primarias, las claves foráneas y los invariantes estructurales de los partidos."""
    required_tables = {"competitions", "matches", "teams", "players", "lineups"}
    missing_tables = required_tables - set(tables)
    if missing_tables:
        raise ValueError(f"Missing structural tables: {sorted(missing_tables)}")

    competitions = tables["competitions"]
    matches = tables["matches"]
    teams = tables["teams"]
    players = tables["players"]
    lineups = tables["lineups"]

    checks: list[str] = [
        assert_unique_key(competitions, ["competition_id", "season_id"], "competitions"),
        assert_unique_key(matches, ["match_id"], "matches"),
        assert_unique_key(teams, ["team_id"], "teams"),
        assert_unique_key(players, ["player_id"], "players"),
        assert_unique_key(lineups, ["match_id", "team_id", "player_id"], "lineups"),
        assert_no_nulls(
            competitions,
            ["competition_name", "season_name", "country_name", "competition_gender"],
            "competitions",
        ),
        assert_no_nulls(
            matches,
            [
                "competition_id",
                "season_id",
                "match_week",
                "match_date",
                "home_team_id",
                "away_team_id",
                "home_score",
                "away_score",
                "match_status",
                "source_commit",
            ],
            "matches",
        ),
        assert_no_nulls(teams, ["team_name", "team_gender"], "teams"),
        assert_no_nulls(players, ["player_name"], "players"),
        assert_no_nulls(lineups, ["jersey_number", "is_starter"], "lineups"),
        assert_foreign_key(
            matches,
            ["competition_id", "season_id"],
            competitions,
            ["competition_id", "season_id"],
            "matches -> competitions",
        ),
        assert_foreign_key(
            matches,
            ["home_team_id"],
            teams,
            ["team_id"],
            "matches.home_team_id -> teams",
        ),
        assert_foreign_key(
            matches,
            ["away_team_id"],
            teams,
            ["team_id"],
            "matches.away_team_id -> teams",
        ),
        assert_foreign_key(
            lineups,
            ["match_id"],
            matches,
            ["match_id"],
            "lineups -> matches",
        ),
        assert_foreign_key(
            lineups,
            ["team_id"],
            teams,
            ["team_id"],
            "lineups -> teams",
        ),
        assert_foreign_key(
            lineups,
            ["player_id"],
            players,
            ["player_id"],
            "lineups -> players",
        ),
    ]

    if (matches["home_team_id"] == matches["away_team_id"]).any():
        raise ValueError("matches: home_team_id and away_team_id must differ")
    if (matches[["home_score", "away_score"]] < 0).any(axis=None):
        raise ValueError("matches: scores must be non-negative")
    checks.append("matches: teams differ and scores are non-negative")

    if lineups.duplicated(subset=["match_id", "player_id"]).any():
        raise ValueError("lineups: a player appears for more than one team in the same match")
    checks.append("lineups: each player appears for one team per match")

    match_index = matches.set_index("match_id")
    for match_id, group in lineups.groupby("match_id", sort=True):
        if match_id not in match_index.index:
            raise ValueError(f"lineups: match {match_id} not found in matches")
        match = match_index.loc[match_id]
        expected_teams = {int(match["home_team_id"]), int(match["away_team_id"])}
        actual_teams = {int(team_id) for team_id in group["team_id"].unique()}
        if actual_teams != expected_teams:
            raise ValueError(
                f"lineups: match {match_id} has teams {sorted(actual_teams)}, "
                f"expected {sorted(expected_teams)}"
            )
    checks.append("lineups: the two teams of every match are present")

    starters = lineups.loc[lineups["is_starter"]]
    starter_counts = starters.groupby(["match_id", "team_id"]).size()
    for match_id, match in match_index.iterrows():
        for team_id in (int(match["home_team_id"]), int(match["away_team_id"])):
            key = (match_id, team_id)
            count = int(starter_counts.get(key, 0))
            if count != 11:
                raise ValueError(
                    f"lineups: match {match_id} team {team_id} has {count} starters, expected 11"
                )
    checks.append("lineups: every team has exactly 11 starting players")

    jersey_rows = lineups.loc[lineups["jersey_number"].notna()]
    duplicated_jerseys = jersey_rows.duplicated(
        subset=["match_id", "team_id", "jersey_number"], keep=False
    )
    if duplicated_jerseys.any():
        examples = jersey_rows.loc[
            duplicated_jerseys, ["match_id", "team_id", "jersey_number", "player_id"]
        ].head(5)
        raise ValueError(
            "lineups: duplicate jersey numbers within a team-match, "
            f"examples: {examples.to_dict('records')}"
        )
    checks.append("lineups: jersey numbers are unique within each team-match")

    return checks


def summarize_structural_tables(tables: dict[str, pd.DataFrame]) -> dict[str, int]:
    """Devuelve el número de filas y las estadísticas de titulares para los metadatos de la ejecución."""
    lineups = tables["lineups"]
    starters = lineups.loc[lineups["is_starter"]]
    lineup_counts = lineups.groupby(["match_id", "team_id"]).size()
    starter_counts = starters.groupby(["match_id", "team_id"]).size()

    return {
        "competitions": int(len(tables["competitions"])),
        "matches": int(len(tables["matches"])),
        "teams": int(len(tables["teams"])),
        "players": int(len(tables["players"])),
        "lineups": int(len(lineups)),
        "starters": int(len(starters)),
        "lineups_per_team_min": int(lineup_counts.min()) if len(lineup_counts) else 0,
        "lineups_per_team_max": int(lineup_counts.max()) if len(lineup_counts) else 0,
        "starters_per_team_min": int(starter_counts.min()) if len(starter_counts) else 0,
        "starters_per_team_max": int(starter_counts.max()) if len(starter_counts) else 0,
    }


def validate_event_tables(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Valida las claves, las referencias, el reloj de partido y los invariantes de los eventos."""
    for table in ("events", "matches", "teams", "players"):
        if table not in tables:
            raise ValueError(f"Missing table required by events validation: {table}")

    events = tables["events"]
    matches = tables["matches"]
    teams = tables["teams"]
    players = tables["players"]

    checks: list[str] = [
        assert_unique_key(events, ["match_id", "event_id"], "events"),
        assert_unique_key(events, ["match_id", "event_index"], "events"),
        assert_no_nulls(
            events,
            [
                "match_id",
                "event_id",
                "event_index",
                "period",
                "type_id",
                "type_name",
                "team_id",
                "is_shootout",
            ],
            "events",
        ),
        assert_foreign_key(
            events[["match_id"]], ["match_id"], matches, ["match_id"], "events -> matches"
        ),
        assert_foreign_key(
            events[["team_id"]], ["team_id"], teams, ["team_id"], "events -> teams"
        ),
        assert_foreign_key(
            events.loc[events["player_id"].notna(), ["player_id"]],
            ["player_id"],
            players,
            ["player_id"],
            "events.player_id -> players",
        ),
        assert_foreign_key(
            events.loc[events["possession_team_id"].notna(), ["possession_team_id"]],
            ["possession_team_id"],
            teams,
            ["team_id"],
            "events.possession_team_id -> teams",
        ),
    ]

    playing = events.loc[~events["is_shootout"].fillna(False)]
    checks.append(
        assert_no_nulls(
            playing,
            [
                "timestamp",
                "local_seconds",
                "elapsed_seconds",
                "period_duration_seconds",
                "timestamp_valid",
            ],
            "events (playing periods)",
        )
    )

    if not events["is_shootout"].fillna(False).eq(events["period"].ge(5)).all():
        raise ValueError("events: is_shootout must match period >= 5")
    checks.append("events: is_shootout matches the period")

    if (playing["local_seconds"] < 0).any():
        raise ValueError("events: local_seconds must be non-negative")
    if (playing["elapsed_seconds"] < 0).any():
        raise ValueError("events: elapsed_seconds must be non-negative")
    checks.append("events: the match clock is non-negative")

    expected_seconds = (
        playing["local_seconds"] + playing["period"].map(NOMINAL_PERIOD_OFFSETS)
    )
    if (
        (playing["minute"] * 60 + playing["second"] - expected_seconds)
        .abs()
        .gt(1.01)
        .any()
    ):
        raise ValueError(
            "events: minute/second disagree with the timestamp by more than 1s"
        )
    checks.append("events: minute/second agree with the timestamp")

    index_ranges = events.groupby("match_id")["event_index"].agg(["min", "max", "count"])
    expected_counts = index_ranges["max"] - index_ranges["min"] + 1
    if not expected_counts.eq(index_ranges["count"]).all():
        raise ValueError("events: event_index is not contiguous within a match")
    checks.append("events: event_index is contiguous within every match")

    ordered = events.sort_values(["match_id", "event_index"])
    previous_max = ordered.groupby("match_id")["elapsed_seconds"].transform(
        lambda values: values.shift(1).cummax()
    )
    expected_regression = (
        ordered["elapsed_seconds"].lt(previous_max - 1e-6).fillna(False)
    )
    if not ordered["clock_regression"].fillna(False).eq(expected_regression).all():
        raise ValueError("events: clock_regression does not match the match clock")
    regressions = int(ordered["clock_regression"].fillna(False).sum())
    checks.append(f"events: clock regressions flagged ({regressions})")

    related = events[["match_id", "related_event_ids"]].explode("related_event_ids")
    related = related.loc[related["related_event_ids"].notna()]
    event_keys = _key_tuples(events, ["match_id", "event_id"])
    unresolved = set(zip(related["match_id"], related["related_event_ids"])) - event_keys
    if unresolved:
        raise ValueError(
            f"events: unresolved related_event_ids, examples: {sorted(unresolved)[:5]}"
        )
    checks.append("events: related_event_ids resolve within the same match")

    # Regla de marcador del notebook de auditoría (paso 23): los goles son los
    # tiros con resultado ``Goal`` más los eventos ``Own Goal For``, excluida la
    # tanda de penaltis (periodo 5).
    goal_mask = ~events["is_shootout"].fillna(False) & (
        events["shot_outcome_name"].eq("Goal").fillna(False)
        | events["type_name"].eq("Own Goal For").fillna(False)
    )
    goals = events.loc[goal_mask].groupby(["match_id", "team_id"]).size()
    mismatches = []
    for match in matches.itertuples(index=False):
        events_score = (
            int(goals.get((match.match_id, match.home_team_id), 0)),
            int(goals.get((match.match_id, match.away_team_id), 0)),
        )
        if events_score != (int(match.home_score), int(match.away_score)):
            mismatches.append(
                {
                    "match_id": int(match.match_id),
                    "metadata_score": (int(match.home_score), int(match.away_score)),
                    "events_score": events_score,
                }
            )
    if mismatches:
        raise ValueError(
            f"events: goals disagree with the match score, examples: {mismatches[:5]}"
        )
    checks.append("events: goals reproduce the match score")

    return checks


def validate_player_minutes(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Valida las claves, las referencias, la cobertura y los invariantes de los minutos."""
    for table in ("player_minutes", "lineups", "matches", "teams", "players"):
        if table not in tables:
            raise ValueError(f"Missing table required by player_minutes validation: {table}")

    minutes = tables["player_minutes"]
    lineups = tables["lineups"]
    matches = tables["matches"]
    teams = tables["teams"]
    players = tables["players"]

    checks: list[str] = [
        assert_unique_key(minutes, ["match_id", "player_id"], "player_minutes"),
        assert_no_nulls(
            minutes,
            [
                "match_id",
                "team_id",
                "player_id",
                "has_positions",
                "has_entry",
                "has_played",
                "seconds_played",
                "minutes_played",
                "match_duration_minutes",
                "period_count",
            ],
            "player_minutes",
        ),
        assert_foreign_key(
            minutes[["match_id"]],
            ["match_id"],
            matches,
            ["match_id"],
            "player_minutes -> matches",
        ),
        assert_foreign_key(
            minutes[["team_id"]],
            ["team_id"],
            teams,
            ["team_id"],
            "player_minutes -> teams",
        ),
        assert_foreign_key(
            minutes[["player_id"]],
            ["player_id"],
            players,
            ["player_id"],
            "player_minutes -> players",
        ),
        assert_foreign_key(
            minutes[["match_id", "team_id", "player_id"]],
            ["match_id", "team_id", "player_id"],
            lineups,
            ["match_id", "team_id", "player_id"],
            "player_minutes -> lineups",
        ),
    ]

    minutes_keys = _key_tuples(minutes, ["match_id", "team_id", "player_id"])
    lineup_keys = _key_tuples(lineups, ["match_id", "team_id", "player_id"])
    if minutes_keys != lineup_keys:
        missing = sorted(lineup_keys - minutes_keys)[:5]
        extra = sorted(minutes_keys - lineup_keys)[:5]
        raise ValueError(
            "player_minutes: coverage differs from lineups, "
            f"missing={missing}, extra={extra}"
        )
    checks.append("player_minutes: one row per squad member")

    if not minutes["has_played"].fillna(False).eq(minutes["has_entry"].fillna(False)).all():
        raise ValueError("player_minutes: has_played must equal has_entry")
    checks.append("player_minutes: participation flags are coherent")

    bench = minutes.loc[~minutes["has_played"].fillna(False)]
    if (bench[["seconds_played", "minutes_played"]] != 0).any(axis=None):
        raise ValueError("player_minutes: non-participants must have zero minutes")
    if bench["sequence_valid"].notna().any():
        raise ValueError("player_minutes: non-participants must not have a sequence result")
    checks.append("player_minutes: non-participants have zero minutes")

    played = minutes.loc[minutes["has_played"].fillna(False)]
    duration_seconds = played["match_duration_minutes"] * 60
    if (played["seconds_played"] < 0).any():
        raise ValueError("player_minutes: seconds_played must be non-negative")
    if (played["seconds_played"] > duration_seconds + 1e-6).any():
        raise ValueError("player_minutes: seconds_played exceeds the match duration")
    valid = played.loc[played["sequence_valid"].fillna(False)]
    if (
        (valid["minutes_played"] * 60 - valid["seconds_played"]).abs().gt(1e-6).any()
    ):
        raise ValueError("player_minutes: minutes_played disagrees with seconds_played")
    checks.append("player_minutes: minutes are within the match duration")

    invalid = played.loc[played["sequence_valid"].fillna(False).eq(False)]
    if (~invalid["needs_review"].fillna(False)).any():
        raise ValueError("player_minutes: invalid sequences must be flagged for review")
    corrected = minutes.loc[minutes["sequence_corrected"].fillna(False)]
    if corrected["correction_reasons"].isna().any():
        raise ValueError("player_minutes: corrections must record a reason")
    checks.append("player_minutes: invalid sequences and corrections are traceable")

    counts = (
        minutes.loc[minutes["seconds_played"] > 0]
        .groupby(["match_id", "team_id"])
        .size()
    )
    match_index = matches.set_index("match_id")
    for match_id, match in match_index.iterrows():
        for team_id in (int(match["home_team_id"]), int(match["away_team_id"])):
            count = int(counts.get((match_id, team_id), 0))
            if count < 11:
                raise ValueError(
                    f"player_minutes: match {match_id} team {team_id} has {count} "
                    "players with minutes, expected at least 11"
                )

    team_seconds = minutes.groupby(["match_id", "team_id"])["seconds_played"].sum()
    duration_by_match = minutes.groupby("match_id")["match_duration_minutes"].first() * 60
    for (match_id, team_id), total in team_seconds.items():
        if total > 11 * duration_by_match.loc[match_id] + 1e-6:
            raise ValueError(
                f"player_minutes: match {match_id} team {team_id} accumulates "
                f"{total:.1f}s, more than 11 players can be on the pitch"
            )
    checks.append("player_minutes: pitch occupancy is coherent")

    if not minutes.groupby("match_id")["match_duration_minutes"].nunique().eq(1).all():
        raise ValueError("player_minutes: match_duration_minutes is not stable per match")
    if minutes["period_count"].lt(2).any():
        raise ValueError("player_minutes: a match must have at least two periods")
    checks.append("player_minutes: match duration and period count are coherent")

    return checks


def summarize_event_tables(tables: dict[str, pd.DataFrame]) -> dict[str, int]:
    """Devuelve las estadísticas de eventos y minutos para los metadatos de la ejecución."""
    events = tables["events"]
    minutes = tables["player_minutes"]
    played = minutes.loc[minutes["has_played"].fillna(False)]

    return {
        "events": int(len(events)),
        "event_types": int(events["type_name"].nunique()),
        "shootout_events": int(events["is_shootout"].fillna(False).sum()),
        "invalid_event_timestamps": int(
            (~events["timestamp_valid"].fillna(True)).sum()
        ),
        "clock_regressions": int(events["clock_regression"].fillna(False).sum()),
        "related_event_links": int(events["related_event_ids"].explode().notna().sum()),
        "player_minutes": int(len(minutes)),
        "players_with_minutes": int(len(played)),
        "players_without_minutes": int(len(minutes) - len(played)),
        "invalid_sequences": int(played["sequence_valid"].fillna(False).eq(False).sum()),
        "corrected_sequences": int(minutes["sequence_corrected"].fillna(False).sum()),
        "needs_review": int(minutes["needs_review"].fillna(False).sum()),
        "minutes_min": float(played["minutes_played"].min()) if len(played) else 0.0,
        "minutes_max": float(played["minutes_played"].max()) if len(played) else 0.0,
        "minutes_total": float(played["minutes_played"].sum()),
    }
def validate_participation_intervals(
    tables: dict[str, pd.DataFrame]
) -> list[str]:
    """Valida los intervalos activos de participación."""

    intervals = tables["participation_intervals"]
    minutes = tables["player_minutes"]
    keys = ["match_id", "team_id", "player_id"]

    checks = [
        assert_unique_key(
            intervals,
            ["match_id", "player_id", "interval_id"],
            "participation_intervals",
        ),
        assert_foreign_key(
            intervals, keys, minutes, keys,
            "participation_intervals -> player_minutes",
        ),
        assert_no_nulls(
            intervals,
            [
                "start_seconds", "end_seconds",
                "start_ms", "end_ms", "duration_seconds",
                "start_period", "start_index",
                "start_event_id", "start_reason", "end_reason",
            ],
            "participation_intervals",
        ),
    ]

    timing = intervals.merge(
        minutes[keys + ["match_duration_minutes"]],
        on=keys,
        validate="many_to_one",
    )

    match_end_ms = (
        timing["match_duration_minutes"] * 60 * 1000
    ).round()

    if (
        timing["start_seconds"].lt(0).any()
        or timing["end_seconds"].lt(
            timing["start_seconds"]
        ).any()
        or timing["start_ms"].lt(0).any()
        or timing["end_ms"].lt(timing["start_ms"]).any()
        or timing["end_ms"].gt(match_end_ms).any()
        or not timing["start_ms"].eq(
            (timing["start_seconds"] * 1000).round()
        ).all()
        or not timing["end_ms"].eq(
            (timing["end_seconds"] * 1000).round()
        ).all()
    ):
        raise ValueError(
            "participation_intervals: invalid time bounds"
        )

    expected_duration = (
        timing["end_ms"] - timing["start_ms"]
    ) / 1000

    if not (
        timing["duration_seconds"] - expected_duration
    ).abs().le(1e-6).all():
        raise ValueError(
            "participation_intervals: inconsistent duration"
        )

    checks.append(
        "participation_intervals: valid time bounds and durations"
    )

    ordered = intervals.sort_values(keys + ["interval_id"])

    expected_ids = ordered.groupby(keys).cumcount() + 1

    if not ordered["interval_id"].eq(expected_ids).all():
        raise ValueError(
            "participation_intervals: non-contiguous interval IDs"
        )

    checks.append(
        "participation_intervals: consecutive interval IDs"
    )

    previous_end = ordered.groupby(keys)["end_ms"].shift()

    if ordered["start_ms"].lt(previous_end).any():
        raise ValueError(
            "participation_intervals: overlapping intervals"
        )

    checks.append(
        "participation_intervals: no overlapping intervals"
    )

    eligible = minutes.loc[
        minutes["has_played"].fillna(False)
        & minutes["sequence_valid"].fillna(False)
    ]

    if _key_tuples(intervals, keys) != _key_tuples(eligible, keys):
        raise ValueError(
            "participation_intervals: participant coverage differs"
        )

    checks.append(
        "participation_intervals: all and only valid participants"
    )

    expected_seconds = eligible.set_index(keys)["seconds_played"]

    actual_seconds = (
        intervals.groupby(keys)["duration_seconds"]
        .sum()
        .reindex(expected_seconds.index)
    )

    if not (
        actual_seconds - expected_seconds
    ).abs().le(1e-6).all():
        raise ValueError(
            "participation_intervals: duration differs from player minutes"
        )

    checks.append(
        "participation_intervals: totals match player minutes"
    )

    return checks