"""Construye la tabla Silver ``player_minutes``.

La reconstrucción sigue las reglas temporales y de participación validadas en
``notebooks/01_data_audit.ipynb``:

* la duración de cada periodo procede de los eventos ``Half End`` y, si un
  periodo tiene cierres contradictorios, se usa el cierre máximo;
* se construye un reloj de partido continuo a partir de los desfases de cada
  periodo;
* las acciones de participación se extraen de las alineaciones, las
  sustituciones, las salidas y reingresos temporales y las tarjetas de expulsión;
* una máquina de estados convierte la secuencia de acciones de cada jugador en
  segundos jugados;
* las secuencias inválidas se revisan con las mismas evidencias y comprobaciones
  de alineación que se usan en el notebook de auditoría.

``player_minutes`` conserva una fila por convocado y partido, incluidos los
jugadores que no participaron (cero minutos), y registra las incidencias y
correcciones de cada secuencia para que todo ajuste sea trazable.
"""

from __future__ import annotations

from typing import Any, Iterable

import pandas as pd

from .events import NOMINAL_PERIOD_OFFSETS, PLAYING_PERIODS, parse_timestamp

TOLERANCE_SECONDS = 1.0

ENTRY_ACTIONS = ("Starting XI", "Substitution On")
FINAL_EXIT_ACTIONS = ("Substitution Off", "Red Card", "Second Yellow", "Permanent Off")
EXIT_ACTIONS = ("Player Off",) + FINAL_EXIT_ACTIONS
CARD_ACTIONS = ("Red Card", "Second Yellow")
GAMEPLAY_TYPES = {
    "Pass",
    "Carry",
    "Shot",
    "Pressure",
    "Ball Receipt*",
    "Ball Recovery",
    "Duel",
    "Interception",
    "Clearance",
    "Dribble",
    "Block",
    "Dispossessed",
    "Miscontrol",
    "Goal Keeper",
}

PLAYER_MINUTES_COLUMNS = [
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
    "sequence_valid",
    "sequence_corrected",
    "issues",
    "correction_reasons",
    "participation_consistent",
    "late_video_start",
    "early_video_end",
    "duration_anomaly",
    "needs_review",
]

PARTICIPATION_COLUMNS = [
    "match_id",
    "team_id",
    "player_id",
    "event_id",
    "period",
    "event_index",
    "timestamp",
    "action",
    "period_offset",
    "duration_seconds_clean",
    "local_seconds",
    "elapsed_seconds",
    "invalid_timestamp",
    "excess_seconds",
    "post_match_discipline",
    "local_seconds_clean",
    "timestamp_corrected",
    "elapsed_seconds_clean",
    "invalid_timestamp_remaining",
]


def parse_position_clock(value: Any) -> float | None:
    """Convierte los relojes ``MM:SS`` de los intervalos posicionales de las alineaciones."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    try:
        minutes, seconds = map(float, str(value).split(":"))
    except (TypeError, ValueError):
        return None
    if minutes < 0 or not 0 <= seconds < 60:
        return None
    return minutes * 60 + seconds


def build_match_periods(match_id: int, events: Iterable[dict[str, Any]]) -> pd.DataFrame:
    """Reconstruye la duración y el desfase continuo de cada periodo de juego."""
    events = list(events)
    periods = sorted(
        {int(event["period"]) for event in events if event["period"] in PLAYING_PERIODS}
        | {1, 2}
    )
    records: list[dict[str, Any]] = []

    for period in periods:
        ends = [
            event
            for event in events
            if event.get("type", {}).get("name") == "Half End"
            and event.get("period") == period
        ]
        end_times = [parse_timestamp(event.get("timestamp")) for event in ends]
        parsed_ends = [value for value in end_times if value is not None]
        unique_raw_ends = {event.get("timestamp") for event in ends}
        unique_end_count = len(unique_raw_ends)

        duration = (
            end_times[0]
            if unique_end_count == 1 and end_times and end_times[0] is not None
            else None
        )
        max_seconds = max(parsed_ends) if parsed_ends else None
        min_seconds = min(parsed_ends) if parsed_ends else None
        duration_clean = duration if duration is not None else max_seconds
        if duration_clean is None:
            raise ValueError(
                f"match {match_id}: missing Half End timestamp for period {period}"
            )

        late_video_start = any(
            event.get("type", {}).get("name") == "Half Start"
            and event.get("period") == period
            and event.get("half_start", {}).get("late_video_start") is True
            for event in events
        )
        early_video_end = any(
            event.get("type", {}).get("name") == "Half End"
            and event.get("period") == period
            and event.get("half_end", {}).get("early_video_end") is True
            for event in events
        )

        if period in (1, 2):
            duration_anomaly = duration_clean is not None and (
                duration_clean < 2700 or duration_clean > 3600
            )
        else:
            duration_anomaly = duration_clean is not None and (
                duration_clean < 900 or duration_clean > 1500
            )

        records.append(
            {
                "match_id": int(match_id),
                "period": int(period),
                "half_end_count": len(ends),
                "unique_end_times": unique_end_count,
                "duration_seconds": duration,
                "max_seconds": max_seconds,
                "min_seconds": min_seconds,
                "duration_seconds_clean": duration_clean,
                "duration_corrected": unique_end_count > 1,
                "difference_seconds": (
                    max_seconds - min_seconds
                    if unique_end_count > 1 and max_seconds is not None and min_seconds is not None
                    else 0.0
                ),
                "duration_anomaly": bool(duration_anomaly),
                "late_video_start": bool(late_video_start),
                "early_video_end": bool(early_video_end),
            }
        )

    frame = pd.DataFrame.from_records(records)
    frame = frame.sort_values(["match_id", "period"]).reset_index(drop=True)
    frame["period_offset"] = (
        frame.groupby("match_id")["duration_seconds_clean"].cumsum()
        - frame["duration_seconds_clean"]
    )
    return frame


def _participation_actions(event: dict[str, Any]) -> list[tuple[int, str]]:
    """Devuelve los pares jugador/acción que representa un evento."""
    event_type = event.get("type", {}).get("name")
    player_id = event.get("player", {}).get("id")
    actions: list[tuple[int, str]] = []

    if event_type == "Starting XI":
        for player in event.get("tactics", {}).get("lineup", []):
            actions.append((player.get("player", {}).get("id"), "Starting XI"))
    elif event_type == "Substitution":
        replacement = event.get("substitution", {}).get("replacement", {}).get("id")
        actions.append((player_id, "Substitution Off"))
        actions.append((replacement, "Substitution On"))
    elif event_type == "Player Off":
        permanent = event.get("player_off", {}).get("permanent", False)
        actions.append((player_id, "Permanent Off" if permanent else "Player Off"))
    elif event_type == "Player On":
        actions.append((player_id, "Player On"))
    elif event_type in ("Foul Committed", "Bad Behaviour"):
        details = event.get(event_type.lower().replace(" ", "_"), {})
        card = details.get("card", {}).get("name")
        if card in CARD_ACTIONS:
            actions.append((player_id, card))

    return [(int(pid), action) for pid, action in actions if pid is not None]


def build_participation_events(
    match_id: int,
    events: Iterable[dict[str, Any]],
    match_periods: pd.DataFrame,
) -> pd.DataFrame:
    """Extrae las acciones de participación y les añade el reloj de partido validado."""
    periods = {
        int(row.period): {
            "offset": row.period_offset,
            "duration": row.duration_seconds_clean,
        }
        for row in match_periods.itertuples(index=False)
    }
    records: list[dict[str, Any]] = []

    for event in events:
        if event.get("period") not in PLAYING_PERIODS:
            continue
        team = event.get("team", {})
        for player_id, action in _participation_actions(event):
            records.append(
                {
                    "match_id": int(match_id),
                    "team_id": team.get("id"),
                    "player_id": player_id,
                    "event_id": event.get("id"),
                    "period": int(event["period"]),
                    "event_index": int(event["index"]),
                    "timestamp": event.get("timestamp"),
                    "action": action,
                }
            )

    columns = [
        "match_id",
        "team_id",
        "player_id",
        "event_id",
        "period",
        "event_index",
        "timestamp",
        "action",
    ]
    if not records:
        return pd.DataFrame(columns=PARTICIPATION_COLUMNS)

    frame = pd.DataFrame.from_records(records, columns=columns)
    frame = frame.merge(
        match_periods[["match_id", "period", "period_offset", "duration_seconds_clean"]],
        on=["match_id", "period"],
        how="left",
        validate="many_to_one",
    )
    frame["local_seconds"] = frame["timestamp"].apply(parse_timestamp)
    frame["elapsed_seconds"] = frame["period_offset"] + frame["local_seconds"]
    frame["invalid_timestamp"] = (
        frame["elapsed_seconds"].isna()
        | frame["local_seconds"].lt(0)
        | (
            frame["duration_seconds_clean"].notna()
            & frame["local_seconds"].gt(frame["duration_seconds_clean"])
        )
    )
    frame["excess_seconds"] = (
        frame["local_seconds"] - frame["duration_seconds_clean"]
    )
    frame["post_match_discipline"] = (
        frame["invalid_timestamp"]
        & frame["excess_seconds"].gt(TOLERANCE_SECONDS)
        & frame["action"].isin(CARD_ACTIONS)
    )

    frame["local_seconds_clean"] = frame["local_seconds"]
    correction_mask = (
        frame["invalid_timestamp"]
        & frame["excess_seconds"].gt(0)
        & frame["excess_seconds"].le(TOLERANCE_SECONDS)
        & ~frame["post_match_discipline"]
    )
    frame.loc[correction_mask, "local_seconds_clean"] = frame.loc[
        correction_mask, "duration_seconds_clean"
    ]
    frame["timestamp_corrected"] = correction_mask
    frame["elapsed_seconds_clean"] = (
        frame["period_offset"] + frame["local_seconds_clean"]
    )
    frame["invalid_timestamp_remaining"] = (
        frame["invalid_timestamp"]
        & ~correction_mask
        & ~frame["post_match_discipline"]
    )

    frame = frame.sort_values(
        ["match_id", "team_id", "player_id", "period", "event_index"]
    ).reset_index(drop=True)

    for column in ("match_id", "team_id", "player_id", "period", "event_index"):
        frame[column] = frame[column].astype("int64")
    for column in (
        "period_offset",
        "duration_seconds_clean",
        "local_seconds",
        "elapsed_seconds",
        "excess_seconds",
        "local_seconds_clean",
        "elapsed_seconds_clean",
    ):
        frame[column] = pd.to_numeric(frame[column], errors="coerce").astype("float64")
    for column in (
        "invalid_timestamp",
        "post_match_discipline",
        "timestamp_corrected",
        "invalid_timestamp_remaining",
    ):
        frame[column] = frame[column].astype("boolean")
    for column in ("event_id", "timestamp", "action"):
        frame[column] = frame[column].astype("string")

    return frame[PARTICIPATION_COLUMNS]


def build_participation_audit(
    lineups: pd.DataFrame,
    participation: pd.DataFrame,
) -> pd.DataFrame:
    """Contrasta la presencia en la alineación con las acciones de participación extraídas."""
    lineup_participation = lineups[
        ["match_id", "team_id", "player_id", "position_interval_count"]
    ].copy()
    lineup_participation["has_positions"] = (
        lineup_participation["position_interval_count"] > 0
    )

    if participation.empty:
        event_participation = pd.DataFrame(
            columns=[
                "match_id",
                "player_id",
                "event_count",
                "has_entry",
                "event_team_id",
                "event_team_count",
            ]
        )
    else:
        entry = participation.assign(
            entry=participation["action"].isin(ENTRY_ACTIONS)
        )
        event_participation = (
            entry.groupby(["match_id", "player_id"])
            .agg(
                event_count=("action", "size"),
                has_entry=("entry", "any"),
                event_team_id=("team_id", "first"),
                event_team_count=("team_id", "nunique"),
            )
            .reset_index()
        )

    audit = lineup_participation.merge(
        event_participation,
        on=["match_id", "player_id"],
        how="outer",
        indicator=True,
        validate="one_to_one",
    )
    audit["has_positions"] = audit["has_positions"].eq(True)
    audit["has_entry"] = audit["has_entry"].eq(True)
    return audit


def calculate_participation(
    group: pd.DataFrame,
    match_duration: float
) -> dict[str, Any]:

    state = "bench"
    entry_event = None
    played_seconds = 0.0
    issues: list[str] = []
    intervals = []
    previous_time = -1.0

    def close_interval(end_seconds, exit_event=None):
        nonlocal played_seconds

        start = entry_event.elapsed_seconds_clean
        played_seconds += end_seconds - start

        intervals.append({
            "start_seconds": start,
            "end_seconds": end_seconds,
            "start_period": entry_event.period,
            "start_index": entry_event.event_index,
            "start_event_id": entry_event.event_id,
            "start_reason": entry_event.action,
            "end_period": (
                exit_event.period
                if exit_event is not None else None
            ),
            "end_index": (
                exit_event.event_index
                if exit_event is not None else None
            ),
            "end_event_id": (
                exit_event.event_id
                if exit_event is not None else None
            ),
            "end_reason": (
                exit_event.action
                if exit_event is not None else "Final Whistle"
            ),
        })

    for event in group.sort_values(
        ["period", "event_index"]
    ).itertuples(index=False):

        time = event.elapsed_seconds_clean
        action = event.action
        invalid = event.invalid_timestamp_remaining

        if (
            pd.isna(invalid)
            or bool(invalid)
            or pd.isna(time)
            or pd.isna(match_duration)
            or not 0 <= time <= match_duration
            or time < previous_time
        ):
            issues.append("Invalid event time")
            continue

        previous_time = time

        if action in ENTRY_ACTIONS:
            if state == "bench":
                entry_event = event
                state = "active"
            else:
                issues.append("Unexpected entry")

        elif action == "Player On":
            if state == "temporary_off":
                entry_event = event
                state = "active"
            else:
                issues.append("Unexpected return")

        elif action == "Player Off":
            if state == "active":
                close_interval(time, event)
                entry_event = None
                state = "temporary_off"
            else:
                issues.append("Unexpected temporary exit")

        elif action in FINAL_EXIT_ACTIONS:
            if state == "active":
                close_interval(time, event)
                entry_event = None
                state = "finished"
            elif state == "temporary_off":
                state = "finished"
            else:
                issues.append("Unexpected final exit")

    if state == "active":
        close_interval(match_duration)

    elif state == "temporary_off":
        issues.append("Unconfirmed final exit")

    if (
        pd.isna(match_duration)
        or not 0 <= played_seconds <= match_duration
    ):
        issues.append("Invalid total duration")

    return {
        "seconds_played": (
            played_seconds if not issues else float("nan")
        ),
        "minutes_played": (
            played_seconds / 60 if not issues else float("nan")
        ),
        "sequence_valid": len(issues) == 0,
        "issues": "; ".join(issues),
        "intervals": intervals if not issues else [],
    }


def build_position_intervals(lineups: dict[int, list[dict[str, Any]]]) -> pd.DataFrame:
    """Aplana los intervalos posicionales de las alineaciones que usa la revisión de correcciones."""
    records: list[dict[str, Any]] = []
    for match_id, teams in lineups.items():
        for team in teams:
            team_id = team.get("team_id")
            for player in team.get("lineup", []):
                for position in player.get("positions") or []:
                    records.append(
                        {
                            "match_id": int(match_id),
                            "team_id": team_id,
                            "player_id": player.get("player_id"),
                            "position_id": position.get("position_id"),
                            "position_name": position.get("position"),
                            "from_raw": position.get("from"),
                            "to_raw": position.get("to"),
                            "from_seconds": parse_position_clock(position.get("from")),
                            "to_seconds": parse_position_clock(position.get("to")),
                            "from_period": position.get("from_period"),
                            "to_period": position.get("to_period"),
                            "start_reason": position.get("start_reason"),
                            "end_reason": position.get("end_reason"),
                        }
                    )

    frame = pd.DataFrame.from_records(records)
    if frame.empty:
        return pd.DataFrame(
            columns=[
                "match_id",
                "team_id",
                "player_id",
                "position_id",
                "position_name",
                "from_raw",
                "to_raw",
                "from_seconds",
                "to_seconds",
                "from_period",
                "to_period",
                "start_reason",
                "end_reason",
            ]
        )
    for column in ("match_id", "team_id", "player_id", "position_id", "from_period", "to_period"):
        frame[column] = frame[column].astype("Int64")
    for column in ("position_name", "from_raw", "to_raw", "start_reason", "end_reason"):
        frame[column] = frame[column].astype("string")
    for column in ("from_seconds", "to_seconds"):
        frame[column] = pd.to_numeric(frame[column], errors="coerce").astype("float64")
    return frame


def _evidence_counts(
    review: pd.DataFrame,
    gameplay_actions: pd.DataFrame,
) -> dict[int, int]:
    """Cuenta, para cada fila revisada, las acciones de juego posteriores hasta la siguiente salida."""
    counts: dict[int, int] = {}
    ordered = review.sort_values(["period", "event_index"])

    for row in ordered.itertuples(index=False):
        exits = ordered.loc[
            ordered["event_index"].gt(row.event_index)
            & ordered["action"].isin(EXIT_ACTIONS),
            "event_index",
        ]
        end_index = exits.min() if not exits.empty else float("inf")
        if gameplay_actions.empty:
            counts[row.event_index] = 0
        else:
            counts[row.event_index] = int(
                (
                    gameplay_actions["event_index"].gt(row.event_index)
                    & gameplay_actions["event_index"].lt(end_index)
                ).sum()
            )
    return counts


def review_invalid_pair(
    review: pd.DataFrame,
    gameplay_actions: pd.DataFrame,
    position_intervals: pd.DataFrame,
    match_duration: float,
) -> tuple[pd.DataFrame, list[dict[str, Any]], dict[str, Any]]:
    """Aplica a una secuencia inválida las dos rondas de correcciones del notebook de auditoría."""
    review = review.sort_values(["period", "event_index"]).reset_index(drop=True).copy()
    review["action_original"] = review["action"]
    review["excluded_from_minutes"] = False
    review["adjustment_reason"] = pd.NA
    corrections: list[dict[str, Any]] = []

    if review.empty:
        result = {
            "seconds_played": float("nan"),
            "minutes_played": float("nan"),
            "sequence_valid": False,
            "issues": "Empty sequence",
        }
        return review, corrections, result

    match_id = int(review["match_id"].iloc[0])
    player_id = int(review["player_id"].iloc[0])
    evidence = _evidence_counts(review, gameplay_actions)

    rows = list(review.iterrows())
    for index in range(1, len(rows)):
        previous_index, previous = rows[index - 1]
        current_index, current = rows[index]
        previous_actions = evidence.get(int(previous["event_index"]), 0)
        current_actions = evidence.get(int(current["event_index"]), 0)

        if (
            previous["action"] in ("Substitution Off", "Second Yellow")
            and current["action"] in CARD_ACTIONS
            and previous_actions == 0
        ):
            review.loc[current_index, "excluded_from_minutes"] = True
            review.loc[current_index, "adjustment_reason"] = "Discipline after final exit"
            corrections.append(
                {
                    "match_id": match_id,
                    "player_id": player_id,
                    "event_id": current["event_id"],
                    "event_index": int(current["event_index"]),
                    "period": int(current["period"]),
                    "timestamp": current["timestamp"],
                    "original_action": current["action"],
                    "corrected_action": "Excluded from minutes",
                    "reason": "Discipline after final exit",
                }
            )
        elif (
            previous["action"] == "Permanent Off"
            and current["action"] == "Player On"
            and current_actions > 0
            and previous_actions == current_actions
        ):
            review.loc[previous_index, "action"] = "Player Off"
            review.loc[previous_index, "adjustment_reason"] = (
                "Return confirmed by gameplay"
            )
            corrections.append(
                {
                    "match_id": match_id,
                    "player_id": player_id,
                    "event_id": previous["event_id"],
                    "event_index": int(previous["event_index"]),
                    "period": int(previous["period"]),
                    "timestamp": previous["timestamp"],
                    "original_action": "Permanent Off",
                    "corrected_action": "Player Off",
                    "reason": "Return confirmed by gameplay",
                }
            )

    valid_events = review.loc[~review["excluded_from_minutes"]]
    result = calculate_participation(valid_events, match_duration)
    if result["sequence_valid"]:
        return review, corrections, result

    rows = list(review.iterrows())
    for index in range(1, len(rows)):
        previous_index, previous = rows[index - 1]
        current = rows[index][1]
        if previous["action"] != "Permanent Off" or current["action"] != "Player On":
            continue
        if pd.isna(current["local_seconds"]):
            continue

        return_clock = (
            NOMINAL_PERIOD_OFFSETS.get(int(current["period"]), 0.0)
            + float(current["local_seconds"])
        )
        confirmed = position_intervals.loc[
            position_intervals["start_reason"].fillna("").str.startswith("Player On")
            & position_intervals["from_period"].eq(int(current["period"]))
            & (
                position_intervals["from_seconds"] - return_clock
            ).abs().le(1)
        ]
        if confirmed.empty:
            continue

        review.loc[previous_index, "action"] = "Player Off"
        review.loc[previous_index, "adjustment_reason"] = (
            "Return supported by lineup intervals"
        )
        corrections.append(
            {
                "match_id": match_id,
                "player_id": player_id,
                "event_id": previous["event_id"],
                "event_index": int(previous["event_index"]),
                "period": int(previous["period"]),
                "timestamp": previous["timestamp"],
                "original_action": "Permanent Off",
                "corrected_action": "Player Off",
                "reason": "Return supported by lineup intervals",
            }
        )

    valid_events = review.loc[~review["excluded_from_minutes"]]
    result = calculate_participation(valid_events, match_duration)
    return review, corrections, result


def build_match_quality(match_periods: pd.DataFrame) -> pd.DataFrame:
    """Agrega por partido los indicadores temporales que usa ``player_minutes``."""
    return (
        match_periods.groupby("match_id", as_index=False)
        .agg(
            period_count=("period", "nunique"),
            late_video_start=("late_video_start", "any"),
            early_video_end=("early_video_end", "any"),
            duration_anomaly=("duration_anomaly", "any"),
            duration_corrected=("duration_corrected", "any"),
        )
        .sort_values("match_id")
        .reset_index(drop=True)
    )


def build_player_minutes(
    lineups: pd.DataFrame,
    raw_lineups: dict[int, list[dict[str, Any]]],
    participation: pd.DataFrame,
    events: pd.DataFrame,
    match_periods: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, list[dict[str, Any]]]:
    """Construye la tabla de minutos por jugador y la lista de correcciones aplicadas."""
    match_durations = (
        match_periods.groupby("match_id")["duration_seconds_clean"].sum()
    )
    match_quality = build_match_quality(match_periods)
    audit = build_participation_audit(lineups, participation)

    if (audit["_merge"] == "right_only").any():
        unmatched = audit.loc[
            audit["_merge"] == "right_only", ["match_id", "player_id"]
        ]
        raise ValueError(
            "player_minutes: participation references players missing from lineups, "
            f"examples: {unmatched.head(5).to_dict('records')}"
        )

    known_teams = audit.loc[audit["event_team_id"].notna()]
    team_mismatch = known_teams.loc[
        known_teams["event_team_id"].ne(known_teams["team_id"])
        | known_teams["event_team_count"].fillna(0).ne(1)
    ]
    if not team_mismatch.empty:
        raise ValueError(
            "player_minutes: participation team does not match the lineup team, "
            f"examples: {team_mismatch.head(5)[['match_id', 'player_id', 'team_id', 'event_team_id']].to_dict('records')}"
        )

    corrections: list[dict[str, Any]] = []
    excluded = participation.loc[
        participation["post_match_discipline"].fillna(False)
    ]
    for row in excluded.itertuples(index=False):
        corrections.append(
            {
                "match_id": int(row.match_id),
                "player_id": int(row.player_id),
                "event_id": row.event_id,
                "event_index": int(row.event_index),
                "period": int(row.period),
                "timestamp": row.timestamp,
                "original_action": row.action,
                "corrected_action": "Excluded from minutes",
                "reason": "Post-match discipline excluded from minutes",
            }
        )

    valid_participation = participation.loc[
        ~participation["post_match_discipline"].fillna(False)
    ]
    active_pairs = audit.loc[audit["has_entry"].eq(True), ["match_id", "player_id"]]
    active_participation = valid_participation.merge(
        active_pairs,
        on=["match_id", "player_id"],
        how="inner",
        validate="many_to_one",
    )

    initial_records: list[dict[str, Any]] = []
    for (match_id, player_id), group in active_participation.groupby(
        ["match_id", "player_id"]
    ):
        match_duration = match_durations.get(match_id, float("nan"))
        result = calculate_participation(group, match_duration)
        initial_records.append(
            {
                "match_id": int(match_id),
                "player_id": int(player_id),
                **result,
            }
        )

    initial = pd.DataFrame.from_records(initial_records)
    if initial.empty:
        initial = pd.DataFrame(
            columns=[
                "match_id",
                "player_id",
                "seconds_played",
                "minutes_played",
                "sequence_valid",
                "issues",
            ]
        )

    invalid = initial.loc[~initial["sequence_valid"]]
    position_intervals = build_position_intervals(raw_lineups)

    if invalid.empty:
        revised = initial.copy()
    else:
        gameplay_actions = events.loc[
            events["period"].isin(PLAYING_PERIODS)
            & events["player_id"].notna()
            & events["type_name"].isin(GAMEPLAY_TYPES),
            ["match_id", "player_id", "event_index", "period", "type_name"],
        ].copy()

        recalculated_records: list[dict[str, Any]] = []
        for row in invalid.itertuples(index=False):
            match_id = int(row.match_id)
            player_id = int(row.player_id)
            review = active_participation.loc[
                (active_participation["match_id"] == match_id)
                & (active_participation["player_id"] == player_id)
            ]
            review_actions = gameplay_actions.loc[
                (gameplay_actions["match_id"] == match_id)
                & (gameplay_actions["player_id"] == player_id)
            ]
            review_positions = position_intervals.loc[
                (position_intervals["match_id"] == match_id)
                & (position_intervals["player_id"] == player_id)
            ]
            _, pair_corrections, result = review_invalid_pair(
                review,
                review_actions,
                review_positions,
                match_durations.get(match_id, float("nan")),
            )
            corrections.extend(pair_corrections)
            recalculated_records.append(
                {
                    "match_id": match_id,
                    "player_id": player_id,
                    **result,
                }
            )

        recalculated = pd.DataFrame.from_records(recalculated_records)
        revised = pd.concat(
            [initial.loc[initial["sequence_valid"]], recalculated],
            ignore_index=True,
        )

    if revised.duplicated(["match_id", "player_id"]).any():
        raise ValueError("player_minutes: duplicate player-match keys after correction")

    corrected_pairs = {
        (int(correction["match_id"]), int(correction["player_id"]))
        for correction in corrections
    }
    correction_reasons: dict[tuple[int, int], list[str]] = {}
    for correction in corrections:
        key = (int(correction["match_id"]), int(correction["player_id"]))
        correction_reasons.setdefault(key, []).append(correction["reason"])

    final = audit[["match_id", "team_id", "player_id", "has_positions", "has_entry"]].copy()
    final["has_played"] = final["has_entry"].eq(True).fillna(False)
    final = final.merge(
        revised[
            [
                "match_id",
                "player_id",
                "seconds_played",
                "minutes_played",
                "sequence_valid",
                "issues",
            ]
        ],
        on=["match_id", "player_id"],
        how="left",
        validate="one_to_one",
    )

    non_participants = ~final["has_played"]
    final.loc[non_participants, ["seconds_played", "minutes_played"]] = 0.0
    final["match_duration_minutes"] = final["match_id"].map(match_durations) / 60
    final = final.merge(
        match_quality,
        on="match_id",
        how="left",
        validate="many_to_one",
    )
    final["sequence_corrected"] = final.apply(
        lambda row: (int(row["match_id"]), int(row["player_id"])) in corrected_pairs,
        axis=1,
    )
    final["correction_reasons"] = final.apply(
        lambda row: "; ".join(
            correction_reasons.get((int(row["match_id"]), int(row["player_id"])), [])
        )
        or pd.NA,
        axis=1,
    )
    final["issues"] = final["issues"].replace("", pd.NA)
    final["participation_consistent"] = final["has_positions"].eq(
        final["has_entry"].fillna(False)
    )
    final.loc[non_participants, "sequence_valid"] = pd.NA
    final["needs_review"] = (
        final["has_played"].fillna(False) & final["sequence_valid"].eq(False)
    ) | (
        ~final["participation_consistent"].fillna(False)
    ) | (
        final["duration_anomaly"].fillna(False)
        | final["late_video_start"].fillna(False)
        | final["early_video_end"].fillna(False)
    )

    for column in ("match_id", "team_id", "player_id"):
        final[column] = final[column].astype("int64")
    for column in (
        "has_positions",
        "has_entry",
        "has_played",
        "sequence_corrected",
        "participation_consistent",
    ):
        final[column] = final[column].astype("boolean")
    for column in (
        "seconds_played",
        "minutes_played",
        "match_duration_minutes",
    ):
        final[column] = pd.to_numeric(final[column], errors="coerce").astype("float64")
    for column in (
        "period_count",
        "late_video_start",
        "early_video_end",
        "duration_anomaly",
        "needs_review",
    ):
        if column in final.columns:
            final[column] = final[column].astype("Int64" if column == "period_count" else "boolean")
    for column in ("sequence_valid",):
        final[column] = final[column].astype("boolean")
    for column in ("issues", "correction_reasons"):
        final[column] = final[column].astype("string")

    final = final.sort_values(["match_id", "team_id", "player_id"]).reset_index(drop=True)
    intervals = build_participation_intervals(
        revised, final
    )

    intervals = build_participation_intervals(revised, final)

    return final[PLAYER_MINUTES_COLUMNS], intervals, corrections

def build_participation_intervals(
    revised: pd.DataFrame,
    player_minutes: pd.DataFrame,
) -> pd.DataFrame:

    columns = [
        "match_id", "player_id", "interval_id",
        "start_seconds", "end_seconds",
        "start_period", "start_index",
        "start_event_id", "start_reason",
        "end_period", "end_index",
        "end_event_id", "end_reason",
    ]

    records = [
        {
            "match_id": row.match_id,
            "player_id": row.player_id,
            "interval_id": interval_id,
            **interval,
        }
        for row in revised.itertuples(index=False)
        if row.sequence_valid
        for interval_id, interval in enumerate(
            row.intervals, 1
        )
    ]

    frame = pd.DataFrame.from_records(
        records, columns=columns
    )

    for column in ("match_id", "player_id", "interval_id"):
        frame[column] = frame[column].astype("int64")

    frame = frame.merge(
        player_minutes[["match_id", "player_id", "team_id"]],
        on=["match_id", "player_id"],
        validate="many_to_one",
    )

    for column in ("start_seconds", "end_seconds"):
        frame[column] = frame[column].astype("float64")

    for column in ("start_period", "end_period",
                   "start_index", "end_index"):
        frame[column] = frame[column].astype("Int64")

    for column in ("start_event_id", "end_event_id",
                   "start_reason", "end_reason"):
        frame[column] = frame[column].astype("string")

    for bound in ("start", "end"):
        frame[f"{bound}_ms"] = (
            frame[f"{bound}_seconds"] * 1000
        ).round().astype("int64")

    frame["duration_seconds"] = (
        frame["end_ms"] - frame["start_ms"]
    ) / 1000

    return frame.sort_values(
        ["match_id", "player_id", "interval_id"]
    ).reset_index(drop=True)
