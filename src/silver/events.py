"""Construye la tabla Silver ``events`` a partir del JSON de eventos de StatsBomb.

StatsBomb guarda cada evento como un documento anidado cuyo contenido depende
del tipo de evento. La tabla Silver conserva una fila por evento, convierte en
columnas los atributos comunes y aplana el contenido específico de cada tipo sin
descartar campos útiles. Las listas que describen un único evento (eventos
relacionados, freeze frames de los tiros y alineaciones tácticas) se conservan
como cadenas JSON o como listas tipadas.

El constructor se guía deliberadamente por los datos: los campos conocidos
reciben un nombre de columna y un tipo estables, y cualquier campo escalar
adicional que aparezca en una muestra futura se añade en lugar de descartarse
sin aviso.
"""

from __future__ import annotations

import json
from typing import Any, Iterable

import pandas as pd

PLAYING_PERIODS = (1, 2, 3, 4)
NOMINAL_PERIOD_OFFSETS = {1: 0.0, 2: 2700.0, 3: 5400.0, 4: 6300.0}

COMMON_COLUMNS = [
    "match_id",
    "event_id",
    "event_index",
    "period",
    "timestamp",
    "minute",
    "second",
    "local_seconds",
    "elapsed_seconds",
    "period_duration_seconds",
    "timestamp_valid",
    "timestamp_excess_seconds",
    "clock_regression",
    "is_shootout",
    "type_id",
    "type_name",
    "possession",
    "possession_team_id",
    "possession_team_name",
    "play_pattern_id",
    "play_pattern_name",
    "team_id",
    "team_name",
    "player_id",
    "player_name",
    "position_id",
    "position_name",
    "location_x",
    "location_y",
    "duration_seconds",
    "under_pressure",
    "counterpress",
    "off_camera",
    "out",
    "related_event_ids",
]

COORDINATE_FIELDS = {
    "location": ("location_x", "location_y"),
    "carry.end_location": ("carry_end_x", "carry_end_y"),
    "goalkeeper.end_location": ("goalkeeper_end_x", "goalkeeper_end_y"),
    "pass.end_location": ("pass_end_x", "pass_end_y"),
    "shot.end_location": ("shot_end_x", "shot_end_y", "shot_end_z"),
}

JSON_FIELDS = {
    "shot.freeze_frame": "shot_freeze_frame_json",
    "tactics.lineup": "tactics_lineup_json",
}

LIST_FIELDS = {
    "related_events": "related_event_ids",
}

# Atributos raíz renombrados a columnas Silver explícitas y que, por tanto, se
# omiten en el aplanado genérico.
ROOT_SPECIAL_KEYS = {"id": "event_id", "index": "event_index", "duration": "duration_seconds"}

# Rutas escalares específicas de cada tipo observadas en el esquema de eventos
# de StatsBomb. La lista es deliberadamente amplia: un campo ausente en una
# muestra se convierte igualmente en una columna tipada y nula, lo que mantiene
# el esquema estable entre manifiestos.
EVENT_SPECIFIC_FIELDS = (
    "50_50.outcome.id",
    "50_50.outcome.name",
    "bad_behaviour.card.id",
    "bad_behaviour.card.name",
    "ball_receipt.outcome.id",
    "ball_receipt.outcome.name",
    "ball_recovery.offensive",
    "ball_recovery.recovery_failure",
    "block.deflection",
    "block.offensive",
    "block.save_block",
    "block.shot_block",
    "clearance.aerial_won",
    "clearance.body_part.id",
    "clearance.body_part.name",
    "clearance.head",
    "clearance.left_foot",
    "clearance.other",
    "clearance.right_foot",
    "dribble.no_touch",
    "dribble.nutmeg",
    "dribble.outcome.id",
    "dribble.outcome.name",
    "dribble.overrun",
    "duel.outcome.id",
    "duel.outcome.name",
    "duel.type.id",
    "duel.type.name",
    "foul_committed.advantage",
    "foul_committed.card.id",
    "foul_committed.card.name",
    "foul_committed.offensive",
    "foul_committed.penalty",
    "foul_committed.type.id",
    "foul_committed.type.name",
    "foul_won.advantage",
    "foul_won.defensive",
    "foul_won.penalty",
    "goalkeeper.body_part.id",
    "goalkeeper.body_part.name",
    "goalkeeper.lost_in_play",
    "goalkeeper.outcome.id",
    "goalkeeper.outcome.name",
    "goalkeeper.position.id",
    "goalkeeper.position.name",
    "goalkeeper.punched_out",
    "goalkeeper.shot_saved_off_target",
    "goalkeeper.shot_saved_to_post",
    "goalkeeper.success_in_play",
    "goalkeeper.technique.id",
    "goalkeeper.technique.name",
    "goalkeeper.type.id",
    "goalkeeper.type.name",
    "half_end.early_video_end",
    "half_start.late_video_start",
    "injury_stoppage.in_chain",
    "interception.outcome.id",
    "interception.outcome.name",
    "miscontrol.aerial_won",
    "pass.aerial_won",
    "pass.angle",
    "pass.assisted_shot_id",
    "pass.backheel",
    "pass.body_part.id",
    "pass.body_part.name",
    "pass.cross",
    "pass.cut_back",
    "pass.deflected",
    "pass.defensive",
    "pass.goal_assist",
    "pass.height.id",
    "pass.height.name",
    "pass.inswinging",
    "pass.launch",
    "pass.length",
    "pass.miscommunication",
    "pass.no_touch",
    "pass.outcome.id",
    "pass.outcome.name",
    "pass.outswinging",
    "pass.overhead",
    "pass.recipient.id",
    "pass.recipient.name",
    "pass.shot_assist",
    "pass.straight",
    "pass.switch",
    "pass.technique.id",
    "pass.technique.name",
    "pass.through_ball",
    "pass.toe",
    "pass.type.id",
    "pass.type.name",
    "player_off.injury",
    "player_off.permanent",
    "shot.aerial_won",
    "shot.body_part.id",
    "shot.body_part.name",
    "shot.deflected",
    "shot.deflected_off_target",
    "shot.first_time",
    "shot.follows_dribble",
    "shot.key_pass_id",
    "shot.one_on_one",
    "shot.open_goal",
    "shot.outcome.id",
    "shot.outcome.name",
    "shot.redirect",
    "shot.saved_off_target",
    "shot.saved_to_post",
    "shot.statsbomb_xg",
    "shot.technique.id",
    "shot.technique.name",
    "shot.type.id",
    "shot.type.name",
    "substitution.outcome.id",
    "substitution.outcome.name",
    "substitution.replacement.id",
    "substitution.replacement.name",
    "tactics.formation",
)

EVENT_INT64_COLUMNS = (
    "match_id",
    "event_index",
    "period",
    "minute",
    "second",
    "type_id",
    "possession",
)

EVENT_INT_COLUMNS = (
    "possession_team_id",
    "play_pattern_id",
    "team_id",
    "player_id",
    "position_id",
    "fifty_fifty_outcome_id",
    "bad_behaviour_card_id",
    "ball_receipt_outcome_id",
    "clearance_body_part_id",
    "dribble_outcome_id",
    "duel_outcome_id",
    "duel_type_id",
    "foul_committed_card_id",
    "foul_committed_type_id",
    "goalkeeper_body_part_id",
    "goalkeeper_outcome_id",
    "goalkeeper_position_id",
    "goalkeeper_technique_id",
    "goalkeeper_type_id",
    "interception_outcome_id",
    "pass_body_part_id",
    "pass_height_id",
    "pass_outcome_id",
    "pass_technique_id",
    "pass_type_id",
    "pass_recipient_id",
    "shot_body_part_id",
    "shot_outcome_id",
    "shot_technique_id",
    "shot_type_id",
    "substitution_outcome_id",
    "substitution_replacement_id",
    "tactics_formation",
)

EVENT_FLOAT_COLUMNS = (
    "local_seconds",
    "elapsed_seconds",
    "period_duration_seconds",
    "timestamp_excess_seconds",
    "duration_seconds",
    "location_x",
    "location_y",
    "carry_end_x",
    "carry_end_y",
    "goalkeeper_end_x",
    "goalkeeper_end_y",
    "pass_angle",
    "pass_end_x",
    "pass_end_y",
    "pass_length",
    "shot_end_x",
    "shot_end_y",
    "shot_end_z",
    "shot_statsbomb_xg",
)

EVENT_BOOL_COLUMNS = (
    "timestamp_valid",
    "clock_regression",
    "is_shootout",
    "under_pressure",
    "counterpress",
    "off_camera",
    "out",
    "ball_recovery_offensive",
    "ball_recovery_recovery_failure",
    "block_deflection",
    "block_offensive",
    "block_save_block",
    "block_shot_block",
    "clearance_aerial_won",
    "clearance_head",
    "clearance_left_foot",
    "clearance_other",
    "clearance_right_foot",
    "dribble_no_touch",
    "dribble_nutmeg",
    "dribble_overrun",
    "foul_committed_advantage",
    "foul_committed_offensive",
    "foul_committed_penalty",
    "foul_won_advantage",
    "foul_won_defensive",
    "foul_won_penalty",
    "goalkeeper_lost_in_play",
    "goalkeeper_punched_out",
    "goalkeeper_shot_saved_off_target",
    "goalkeeper_shot_saved_to_post",
    "goalkeeper_success_in_play",
    "half_end_early_video_end",
    "half_start_late_video_start",
    "injury_stoppage_in_chain",
    "miscontrol_aerial_won",
    "pass_aerial_won",
    "pass_backheel",
    "pass_cross",
    "pass_cut_back",
    "pass_deflected",
    "pass_defensive",
    "pass_goal_assist",
    "pass_inswinging",
    "pass_launch",
    "pass_miscommunication",
    "pass_no_touch",
    "pass_outswinging",
    "pass_overhead",
    "pass_shot_assist",
    "pass_straight",
    "pass_switch",
    "pass_through_ball",
    "pass_toe",
    "player_off_injury",
    "player_off_permanent",
    "shot_aerial_won",
    "shot_deflected",
    "shot_deflected_off_target",
    "shot_first_time",
    "shot_follows_dribble",
    "shot_one_on_one",
    "shot_open_goal",
    "shot_redirect",
    "shot_saved_off_target",
    "shot_saved_to_post",
)

EVENT_STRING_COLUMNS = (
    "event_id",
    "timestamp",
    "type_name",
    "possession_team_name",
    "play_pattern_name",
    "team_name",
    "player_name",
    "position_name",
    "pass_assisted_shot_id",
    "shot_key_pass_id",
    "shot_freeze_frame_json",
    "tactics_lineup_json",
)

EVENT_LIST_COLUMNS = ("related_event_ids",)


def _column_name(path: str) -> str:
    """Convierte la ruta aplanada de un campo de StatsBomb en un nombre de columna snake_case."""
    path = path.replace("50_50", "fifty_fifty")
    path = path.replace(".", "_").replace("/", "_").replace("-", "_")
    if path and path[0].isdigit():
        path = f"field_{path}"
    return path


SPECIFIC_COLUMNS = tuple(_column_name(path) for path in EVENT_SPECIFIC_FIELDS)
COORDINATE_COLUMNS = tuple(
    column for columns in COORDINATE_FIELDS.values() for column in columns
)
JSON_COLUMNS = tuple(JSON_FIELDS.values())

EVENT_COLUMNS = list(
    dict.fromkeys(
        COMMON_COLUMNS
        + list(SPECIFIC_COLUMNS)
        + list(COORDINATE_COLUMNS)
        + list(JSON_COLUMNS)
    )
)


def parse_timestamp(value: Any) -> float | None:
    """Convierte un timestamp de StatsBomb ``HH:MM:SS.mmm`` en segundos."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    try:
        return pd.to_timedelta(value).total_seconds()
    except (TypeError, ValueError):
        return None


def _flatten_value(path: str, value: Any, output: dict[str, Any]) -> None:
    if path in COORDINATE_FIELDS:
        columns = COORDINATE_FIELDS[path]
        if isinstance(value, list):
            for column, component in zip(columns, value):
                output[column] = float(component) if component is not None else None
        return

    if path in JSON_FIELDS:
        column = JSON_FIELDS[path]
        output[column] = (
            json.dumps(value, ensure_ascii=False) if value is not None else None
        )
        return

    if path in LIST_FIELDS:
        column = LIST_FIELDS[path]
        output[column] = list(value) if value else []
        return

    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}" if path else key
            _flatten_value(child_path, child, output)
        return

    if isinstance(value, list):
        column = f"{_column_name(path)}_json"
        output[column] = json.dumps(value, ensure_ascii=False)
        return

    output[_column_name(path)] = value


def flatten_event(event: dict[str, Any]) -> dict[str, Any]:
    """Aplana el contenido anidado del evento conservando los atributos específicos del tipo."""
    output: dict[str, Any] = {}
    for key, value in event.items():
        if key in ROOT_SPECIAL_KEYS:
            continue
        _flatten_value(key, value, output)

    for key, column in ROOT_SPECIAL_KEYS.items():
        output[column] = event.get(key)
    if "related_event_ids" not in output:
        output["related_event_ids"] = []
    return output


def _period_lookup(match_periods: pd.DataFrame) -> dict[int, dict[str, Any]]:
    return {
        int(row.period): {
            "offset": row.period_offset,
            "duration": row.duration_seconds_clean,
        }
        for row in match_periods.itertuples(index=False)
    }


def build_event_records(
    match_id: int,
    events: Iterable[dict[str, Any]],
    match_periods: pd.DataFrame,
) -> list[dict[str, Any]]:
    """Construye los registros Silver aplanados de un partido."""
    periods = _period_lookup(match_periods)
    records: list[dict[str, Any]] = []

    for event in events:
        record = flatten_event(event)
        record["match_id"] = int(match_id)

        period = int(event["period"])
        local_seconds = parse_timestamp(event.get("timestamp"))
        record["local_seconds"] = local_seconds
        period_info = periods.get(period)

        if period in PLAYING_PERIODS and period_info is not None:
            duration = period_info["duration"]
            offset = period_info["offset"]
            record["period_duration_seconds"] = duration
            record["timestamp_valid"] = (
                local_seconds is not None
                and duration is not None
                and 0 <= local_seconds <= duration
            )
            record["timestamp_excess_seconds"] = (
                local_seconds - duration
                if local_seconds is not None and duration is not None
                else None
            )
            record["elapsed_seconds"] = (
                offset + local_seconds
                if local_seconds is not None and offset is not None
                else None
            )
            record["is_shootout"] = False
        else:
            record["period_duration_seconds"] = None
            record["timestamp_valid"] = None
            record["timestamp_excess_seconds"] = None
            record["elapsed_seconds"] = None
            record["is_shootout"] = period >= 5

        records.append(record)

    return records


def _infer_dtype(values: list[Any]) -> str:
    """Infiere un tipo anulable a partir de los valores originales de una columna no catalogada.

    La inferencia usa los valores JSON originales en lugar de la columna del
    DataFrame, porque los valores ausentes convertirían las columnas enteras en
    decimales.
    """
    values = [value for value in values if value is not None]
    if not values:
        return "string"
    if all(isinstance(value, bool) for value in values):
        return "boolean"
    if all(isinstance(value, int) and not isinstance(value, bool) for value in values):
        return "Int64"
    if all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in values):
        return "float64"
    return "string"


def build_events_table(records: Iterable[dict[str, Any]]) -> pd.DataFrame:
    """Completa la tabla de eventos con un orden de columnas y unos tipos estables."""
    records = list(records)
    extra_columns = sorted(
        {key for record in records for key in record} - set(EVENT_COLUMNS)
    )
    columns = list(EVENT_COLUMNS) + extra_columns
    frame = pd.DataFrame.from_records(records, columns=columns)

    for column in EVENT_INT64_COLUMNS:
        frame[column] = frame[column].astype("int64")
    for column in EVENT_INT_COLUMNS:
        frame[column] = frame[column].astype("Int64")
    for column in EVENT_FLOAT_COLUMNS:
        frame[column] = pd.to_numeric(frame[column], errors="coerce").astype("float64")
    for column in EVENT_BOOL_COLUMNS:
        frame[column] = frame[column].astype("boolean")
    for column in EVENT_STRING_COLUMNS:
        frame[column] = frame[column].astype("string")
    for column in EVENT_LIST_COLUMNS:
        frame[column] = frame[column].apply(
            lambda value: list(value) if isinstance(value, list) else []
        )

    explicit = set(
        EVENT_INT64_COLUMNS
        + EVENT_INT_COLUMNS
        + EVENT_FLOAT_COLUMNS
        + EVENT_BOOL_COLUMNS
        + EVENT_STRING_COLUMNS
        + EVENT_LIST_COLUMNS
    )
    for column in extra_columns:
        if column in explicit:
            continue
        dtype = _infer_dtype([record.get(column) for record in records])
        frame[column] = frame[column].astype(dtype)

    # Las columnas de texto restantes (sobre todo etiquetas ``*_name``) comparten
    # el tipo de texto anulable de las columnas explícitas.
    list_columns = set(EVENT_LIST_COLUMNS)
    for column in frame.columns:
        if column not in list_columns and (
            frame[column].dtype == object or pd.api.types.is_string_dtype(frame[column])
        ):
            frame[column] = frame[column].astype("string")

    frame = frame.sort_values(["match_id", "event_index"]).reset_index(drop=True)
    previous_max = frame.groupby("match_id")["elapsed_seconds"].transform(
        lambda values: values.shift(1).cummax()
    )
    frame["clock_regression"] = (
        frame["elapsed_seconds"].lt(previous_max - 1e-6).fillna(False).astype("boolean")
    )
    return frame[columns]
