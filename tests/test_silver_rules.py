"""Pruebas de las reglas Silver de ``events`` y ``player_minutes``.

Las pruebas unitarias cubren, con pequeñas entradas sintéticas, las reglas
temporales y de participación validadas en ``notebooks/01_data_audit.ipynb``.
Las pruebas de integración reconstruyen el partido piloto (Espanyol 1-0 Getafe,
``match_id=3825565``), que contiene un gol, una segunda amarilla y una salida
temporal seguida de un reingreso y una sustitución.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.silver.build_silver import build
from src.silver.events import build_event_records, build_events_table, flatten_event
from src.silver.io import DEFAULT_BRONZE_DIR, DEFAULT_MANIFEST
from src.silver.participation import (
    build_match_periods,
    build_participation_events,
    calculate_participation,
    review_invalid_pair,
)
from src.silver.validation import validate_event_tables, validate_player_minutes

PILOT_MATCH_ID = 3825565


def _event(index: int, period: int, timestamp: str, type_name: str, **extra) -> dict:
    event = {
        "id": f"e{index}",
        "index": index,
        "period": period,
        "timestamp": timestamp,
        "minute": 0,
        "second": 0,
        "type": {"id": index, "name": type_name},
        "possession": 1,
        "team": {"id": 1, "name": "Team"},
    }
    event.update(extra)
    return event


def _sequence(rows: list[tuple[int, float, str]]) -> pd.DataFrame:
    """Filas de participación como tuplas (event_index, elapsed_seconds_clean, action)."""
    return pd.DataFrame(
        {
            "match_id": 1,
            "player_id": 10,
            "event_id": [f"e{index}" for index, _, _ in rows],
            "period": 1,
            "event_index": [index for index, _, _ in rows],
            "timestamp": "00:00:00.000",
            "local_seconds": [time for _, time, _ in rows],
            "elapsed_seconds_clean": [time for _, time, _ in rows],
            "action": [action for _, _, action in rows],
            "invalid_timestamp_remaining": False,
        }
    )


class MatchClockTest(unittest.TestCase):
    def test_conflicting_half_ends_use_the_maximum(self) -> None:
        events = [
            _event(1, 1, "00:45:10.000", "Half End"),
            _event(2, 1, "00:45:12.500", "Half End"),
            _event(3, 2, "00:47:00.000", "Half End"),
            _event(4, 2, "00:47:00.000", "Half End"),
        ]
        periods = build_match_periods(1, events).set_index("period")
        self.assertEqual(periods.loc[1, "duration_seconds_clean"], 2712.5)
        self.assertTrue(periods.loc[1, "duration_corrected"])
        self.assertEqual(periods.loc[1, "difference_seconds"], 2.5)
        self.assertFalse(periods.loc[2, "duration_corrected"])
        self.assertEqual(periods.loc[2, "period_offset"], 2712.5)

    def test_missing_half_end_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            build_match_periods(1, [_event(1, 1, "00:45:00.000", "Half End")])

    def test_timestamp_tolerance_only_corrects_small_positive_excess(self) -> None:
        events = [
            _event(1, 1, "00:45:00.000", "Half End"),
            _event(2, 2, "00:45:00.000", "Half End"),
            _event(3, 1, "00:45:00.600", "Player On", player={"id": 10}),
            _event(
                4,
                2,
                "00:45:02.000",
                "Bad Behaviour",
                player={"id": 11},
                bad_behaviour={"card": {"name": "Red Card"}},
            ),
        ]
        periods = build_match_periods(1, events)
        participation = build_participation_events(1, events, periods).set_index("event_id")

        corrected = participation.loc["e3"]
        self.assertTrue(corrected["timestamp_corrected"])
        self.assertEqual(corrected["local_seconds"], 2700.6)
        self.assertEqual(corrected["local_seconds_clean"], 2700.0)
        self.assertFalse(corrected["invalid_timestamp_remaining"])

        late_card = participation.loc["e4"]
        self.assertTrue(late_card["post_match_discipline"])
        self.assertFalse(late_card["timestamp_corrected"])
        self.assertFalse(late_card["invalid_timestamp_remaining"])


class StateMachineTest(unittest.TestCase):
    def test_full_match_starter(self) -> None:
        result = calculate_participation(_sequence([(1, 0.0, "Starting XI")]), 5400.0)
        self.assertTrue(result["sequence_valid"])
        self.assertEqual(result["seconds_played"], 5400.0)

    def test_temporary_exit_return_and_substitution(self) -> None:
        sequence = _sequence(
            [
                (1, 0.0, "Starting XI"),
                (2, 1000.0, "Player Off"),
                (3, 1100.0, "Player On"),
                (4, 2000.0, "Substitution Off"),
            ]
        )
        result = calculate_participation(sequence, 5400.0)
        self.assertTrue(result["sequence_valid"])
        self.assertEqual(result["seconds_played"], 1900.0)

    def test_second_yellow_ends_participation(self) -> None:
        sequence = _sequence([(1, 600.0, "Substitution On"), (2, 3000.0, "Second Yellow")])
        result = calculate_participation(sequence, 5400.0)
        self.assertEqual(result["seconds_played"], 2400.0)

    def test_unconfirmed_temporary_exit_is_invalid(self) -> None:
        sequence = _sequence([(1, 0.0, "Starting XI"), (2, 100.0, "Player Off")])
        result = calculate_participation(sequence, 5400.0)
        self.assertFalse(result["sequence_valid"])
        self.assertIn("Unconfirmed final exit", result["issues"])
        self.assertTrue(pd.isna(result["seconds_played"]))

    def test_discipline_after_final_exit_is_excluded(self) -> None:
        sequence = _sequence(
            [
                (1, 0.0, "Starting XI"),
                (2, 3000.0, "Substitution Off"),
                (3, 3200.0, "Red Card"),
            ]
        )
        self.assertFalse(calculate_participation(sequence, 5400.0)["sequence_valid"])

        empty_actions = pd.DataFrame(columns=["event_index"])
        review, corrections, result = review_invalid_pair(
            sequence, empty_actions, pd.DataFrame(), 5400.0
        )
        self.assertTrue(result["sequence_valid"])
        self.assertEqual(result["seconds_played"], 3000.0)
        self.assertEqual([c["reason"] for c in corrections], ["Discipline after final exit"])
        self.assertTrue(review.loc[review["event_index"].eq(3), "excluded_from_minutes"].all())

    def test_permanent_off_followed_by_gameplay_becomes_temporary(self) -> None:
        sequence = _sequence(
            [
                (1, 0.0, "Starting XI"),
                (2, 1000.0, "Permanent Off"),
                (3, 1100.0, "Player On"),
            ]
        )
        gameplay = pd.DataFrame({"event_index": [4, 5]})
        _, corrections, result = review_invalid_pair(
            sequence, gameplay, pd.DataFrame(), 5400.0
        )
        self.assertEqual([c["reason"] for c in corrections], ["Return confirmed by gameplay"])
        self.assertTrue(result["sequence_valid"])
        self.assertEqual(result["seconds_played"], 1000.0 + 4300.0)

    def test_participation_intervals(self):
        sequence = _sequence([
            (1, 0.0, "Starting XI"),
            (2, 1000.0, "Player Off"),
            (3, 1100.0, "Player On"),
            (4, 2000.0, "Substitution Off"),
        ])

        result = calculate_participation(
            sequence, 5400.0
        )

        intervals = result["intervals"]

        self.assertEqual(len(intervals), 2)

        self.assertEqual(
            intervals[0]["start_seconds"], 0.0
        )
        self.assertEqual(
            intervals[0]["end_seconds"], 1000.0
        )
        self.assertEqual(
            intervals[1]["start_seconds"], 1100.0
        )
        self.assertEqual(
            intervals[1]["end_seconds"], 2000.0
        )

        self.assertEqual(
            sum(
                i["end_seconds"] - i["start_seconds"]
                for i in intervals
            ),
            result["seconds_played"]
        )

    def test_interval_final_whistle(self):
        sequence = _sequence([
            (1, 0.0, "Starting XI")
        ])

        result = calculate_participation(
            sequence, 5400.0
        )

        interval = result["intervals"][0]

        self.assertEqual(interval["end_seconds"], 5400.0)
        self.assertEqual(interval["end_reason"], "Final Whistle")

    def test_invalid_sequence_has_no_intervals(self):
        sequence = _sequence([
            (1, 0.0, "Starting XI"),
            (2, 1000.0, "Player Off"),
        ])

        result = calculate_participation(
            sequence, 5400.0
        )

        self.assertFalse(result["sequence_valid"])
        self.assertEqual(result["intervals"], [])


class EventFlatteningTest(unittest.TestCase):
    def test_nested_payload_is_flattened(self) -> None:
        record = flatten_event(
            {
                "id": "a",
                "index": 1,
                "duration": 1.5,
                "location": [10.0, 20.0],
                "related_events": ["b"],
                "pass": {"end_location": [30.0, 40.0], "recipient": {"id": 7}},
                "shot": {"end_location": [120.0, 40.0, 1.2]},
                "50_50": {"outcome": {"name": "Won"}},
            }
        )
        self.assertEqual(record["event_id"], "a")
        self.assertEqual(record["duration_seconds"], 1.5)
        self.assertEqual((record["location_x"], record["location_y"]), (10.0, 20.0))
        self.assertEqual((record["pass_end_x"], record["pass_end_y"]), (30.0, 40.0))
        self.assertEqual(record["shot_end_z"], 1.2)
        self.assertEqual(record["pass_recipient_id"], 7)
        self.assertEqual(record["fifty_fifty_outcome_name"], "Won")
        self.assertEqual(record["related_event_ids"], ["b"])

    def test_unlisted_integer_field_keeps_integer_dtype(self) -> None:
        events = [
            _event(1, 1, "00:45:00.000", "Half End"),
            _event(2, 2, "00:45:00.000", "Half End"),
            _event(3, 1, "00:00:00.000", "Pass", new_block={"counter": 3}),
        ]
        periods = build_match_periods(1, events)
        table = build_events_table(build_event_records(1, events, periods))
        self.assertEqual(str(table["new_block_counter"].dtype), "Int64")
        self.assertNotIn("2", table.columns)
        self.assertNotIn(2, table.columns)


class PilotEventsAndMinutesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        bronze_ready = (DEFAULT_BRONZE_DIR / "competitions.json").exists()
        if not DEFAULT_MANIFEST.exists() or not bronze_ready:
            raise unittest.SkipTest("Pilot manifest or Bronze data is not available")

        cls._temporary_dir = tempfile.TemporaryDirectory()
        cls.result = build(
            manifest_path=DEFAULT_MANIFEST,
            bronze_dir=DEFAULT_BRONZE_DIR,
            output_dir=cls._temporary_dir.name,
        )
        cls.tables = cls.result["tables"]
        cls.output_dir = Path(cls._temporary_dir.name)
        cls.minutes = cls.tables["player_minutes"].set_index("player_id")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._temporary_dir.cleanup()

    def test_all_eight_tables_are_written(self) -> None:
        for table_name in (
            "competitions",
            "matches",
            "teams",
            "players",
            "lineups",
            "events",
            "player_minutes",
            "participation_intervals",
        ):
            self.assertTrue(
                (self.output_dir / f"{table_name}.parquet").exists()
            )

    def test_events_table(self) -> None:
        events = self.tables["events"]
        self.assertEqual(len(events), 3296)
        self.assertTrue(events["event_id"].is_unique)
        self.assertEqual(events["type_name"].nunique(), 28)
        self.assertFalse(events["is_shootout"].any())
        self.assertTrue(events["timestamp_valid"].all())
        self.assertFalse(any(column.isdigit() for column in events.columns))
        self.assertEqual(str(events["tactics_formation"].dtype), "Int64")

    def test_events_parquet_round_trip(self) -> None:
        stored = pd.read_parquet(self.output_dir / "events.parquet")
        self.assertEqual(list(stored.columns), list(self.tables["events"].columns))
        self.assertEqual(len(stored), 3296)

    def test_match_clock(self) -> None:
        duration = self.tables["player_minutes"]["match_duration_minutes"].iloc[0]
        self.assertAlmostEqual(duration, 94.0357, places=4)
        self.assertEqual(self.tables["player_minutes"]["period_count"].iloc[0], 2)

    def test_player_minutes_coverage(self) -> None:
        minutes = self.tables["player_minutes"]
        self.assertEqual(len(minutes), 36)
        self.assertEqual(int(minutes["has_played"].sum()), 28)
        self.assertTrue(minutes["sequence_valid"].dropna().all())
        self.assertFalse(minutes["needs_review"].any())
        bench = minutes.loc[~minutes["has_played"]]
        self.assertTrue(bench["seconds_played"].eq(0).all())

    def test_second_yellow_ends_participation(self) -> None:
        # Santiago Vergini: titular expulsado en el 36:06.552 de la segunda parte.
        self.assertAlmostEqual(self.minutes.loc[27403, "seconds_played"], 4869.084, places=3)

    def test_temporary_exit_is_not_counted(self) -> None:
        # Álvaro González: sale en el 31:25.030, vuelve en el 31:45.179 y es sustituido en el 31:45.925.
        self.assertAlmostEqual(self.minutes.loc[6762, "seconds_played"], 4588.308, places=3)

    def test_team_occupancy_below_eleven_players(self) -> None:
        minutes = self.tables["player_minutes"]
        duration = minutes["match_duration_minutes"].iloc[0] * 60
        totals = minutes.groupby("team_id")["seconds_played"].sum()
        self.assertTrue((totals <= 11 * duration + 1e-3).all())

    def test_event_and_minutes_validations_pass(self) -> None:
        checks = validate_event_tables(self.tables) + validate_player_minutes(self.tables)
        self.assertIn("events: goals reproduce the match score", checks)

    def test_score_mismatch_is_rejected(self) -> None:
        tables = dict(self.tables)
        tables["matches"] = self.tables["matches"].assign(home_score=2)
        with self.assertRaisesRegex(ValueError, "match score"):
            validate_event_tables(tables)

    def test_minutes_above_duration_are_rejected(self) -> None:
        tables = dict(self.tables)
        minutes = self.tables["player_minutes"].copy()
        minutes.loc[minutes["player_id"].eq(27403), "seconds_played"] = 10_000.0
        tables["player_minutes"] = minutes
        with self.assertRaisesRegex(ValueError, "exceeds the match duration"):
            validate_player_minutes(tables)

    def test_missing_squad_member_is_rejected(self) -> None:
        tables = dict(self.tables)
        tables["player_minutes"] = self.tables["player_minutes"].iloc[1:]
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            validate_player_minutes(tables)


if __name__ == "__main__":
    unittest.main()
