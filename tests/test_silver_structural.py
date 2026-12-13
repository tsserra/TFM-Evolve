"""Pruebas estructurales de Silver: integración del piloto y protecciones del validador."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.silver.build_silver import build
from src.silver.io import DEFAULT_BRONZE_DIR, DEFAULT_MANIFEST
from src.silver.validation import validate_structural_tables


class PilotStructuralIntegrationTest(unittest.TestCase):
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

    @classmethod
    def tearDownClass(cls) -> None:
        cls._temporary_dir.cleanup()

    def test_parquet_files_and_run_info_are_written(self) -> None:
        for table_name in ("competitions", "matches", "teams", "players", "lineups"):
            self.assertTrue((self.output_dir / f"{table_name}.parquet").exists())
        self.assertTrue((self.output_dir / "run_info.json").exists())

    def test_row_counts(self) -> None:
        self.assertEqual(len(self.tables["competitions"]), 1)
        self.assertEqual(len(self.tables["matches"]), 1)
        self.assertEqual(len(self.tables["teams"]), 2)
        self.assertEqual(len(self.tables["players"]), 36)
        self.assertEqual(len(self.tables["lineups"]), 36)

    def test_competition_and_match_values(self) -> None:
        competition = self.tables["competitions"].iloc[0]
        self.assertEqual(competition["competition_id"], 11)
        self.assertEqual(competition["season_id"], 27)
        self.assertEqual(competition["competition_name"], "La Liga")
        self.assertEqual(competition["season_name"], "2015/2016")
        self.assertEqual(competition["country_name"], "Spain")

        match = self.tables["matches"].iloc[0]
        self.assertEqual(match["match_id"], 3825565)
        self.assertEqual(match["match_week"], 1)
        self.assertEqual(str(match["match_date"]), "2015-08-22")
        self.assertEqual(match["home_team_id"], 214)
        self.assertEqual(match["away_team_id"], 216)
        self.assertEqual((match["home_score"], match["away_score"]), (1, 0))
        self.assertEqual(match["match_status"], "available")
        self.assertEqual(match["source_commit"], "4b73468fc5b0f1950f9f66fada70ad3a4f9327cb")

    def test_teams_and_players(self) -> None:
        teams = self.tables["teams"].set_index("team_id")
        self.assertEqual(set(teams.index), {214, 216})
        self.assertEqual(teams.loc[214, "team_name"], "Espanyol")
        self.assertEqual(teams.loc[216, "team_name"], "Getafe")

        players = self.tables["players"]
        self.assertTrue(players["player_id"].is_unique)
        self.assertTrue(players["player_name"].notna().all())

    def test_lineups_and_starters(self) -> None:
        lineups = self.tables["lineups"]
        self.assertEqual(lineups.groupby("team_id").size().to_dict(), {214: 18, 216: 18})
        starters = lineups.loc[lineups["is_starter"]]
        self.assertEqual(starters.groupby("team_id").size().to_dict(), {214: 11, 216: 11})
        self.assertTrue(starters["position_interval_count"].gt(0).all())

    def test_structural_validation_passes(self) -> None:
        checks = validate_structural_tables(self.tables)
        self.assertGreaterEqual(len(checks), 21)


class StructuralValidationGuardTest(unittest.TestCase):
    def _tables(self) -> dict[str, pd.DataFrame]:
        return {
            "competitions": pd.DataFrame(
                {
                    "competition_id": [11],
                    "season_id": [27],
                    "competition_name": ["La Liga"],
                    "season_name": ["2015/2016"],
                    "country_name": ["Spain"],
                    "competition_gender": ["male"],
                    "competition_youth": pd.array([False], dtype="boolean"),
                    "competition_international": pd.array([False], dtype="boolean"),
                }
            ),
            "matches": pd.DataFrame(
                {
                    "match_id": [1],
                    "competition_id": [11],
                    "season_id": [27],
                    "match_week": [1],
                    "match_date": ["2015-08-22"],
                    "home_team_id": [10],
                    "away_team_id": [20],
                    "home_score": [1],
                    "away_score": [0],
                    "match_status": ["available"],
                    "source_commit": ["abc"],
                }
            ),
            "teams": pd.DataFrame(
                {
                    "team_id": [10, 20],
                    "team_name": ["Home", "Away"],
                    "team_gender": ["male", "male"],
                }
            ),
            "players": pd.DataFrame(
                {
                    "player_id": list(range(100, 136)),
                    "player_name": [f"Player {index}" for index in range(36)],
                }
            ),
            "lineups": pd.DataFrame(
                {
                    "match_id": [1] * 36,
                    "team_id": [10] * 18 + [20] * 18,
                    "player_id": list(range(100, 136)),
                    "jersey_number": list(range(1, 19)) * 2,
                    "is_starter": [True] * 11 + [False] * 7 + [True] * 11 + [False] * 7,
                    "position_interval_count": [1] * 11 + [0] * 7 + [1] * 11 + [0] * 7,
                }
            ),
        }

    def test_valid_fixture_passes(self) -> None:
        self.assertGreaterEqual(len(validate_structural_tables(self._tables())), 21)

    def test_duplicate_primary_key_is_rejected(self) -> None:
        tables = self._tables()
        tables["competitions"] = pd.concat(
            [tables["competitions"], tables["competitions"]], ignore_index=True
        )
        with self.assertRaises(ValueError):
            validate_structural_tables(tables)

    def test_unresolved_foreign_key_is_rejected(self) -> None:
        tables = self._tables()
        tables["matches"].loc[0, "home_team_id"] = 999
        with self.assertRaises(ValueError):
            validate_structural_tables(tables)

    def test_wrong_starter_count_is_rejected(self) -> None:
        tables = self._tables()
        tables["lineups"].loc[0, "is_starter"] = False
        with self.assertRaises(ValueError):
            validate_structural_tables(tables)

    def test_duplicate_jersey_is_rejected(self) -> None:
        tables = self._tables()
        tables["lineups"].loc[1, "jersey_number"] = tables["lineups"].loc[0, "jersey_number"]
        with self.assertRaises(ValueError):
            validate_structural_tables(tables)


if __name__ == "__main__":
    unittest.main()
