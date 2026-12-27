
import unittest
import tempfile
from pathlib import Path

from player import Player
from game import Game
from running_game import RunningGame
from game_result import GameResult
from game_storage import GameStorage


class TestMemoryMatchGame(unittest.TestCase):

    # Create a new player and game before each test
    def setUp(self):
        self.player = Player("Marwa")
        self.running_game = RunningGame(self.player, "Easy")

    # ----------------------------------
    # 1. Player tests
    # ----------------------------------

    def test_create_player(self):
        self.assertEqual(self.player.name, "Marwa")

    # ----------------------------------
    # 2. Game difficulty tests
    # ----------------------------------

    def test_easy_level(self):
        game = Game("Easy")

        self.assertEqual(game.rows, 3)
        self.assertEqual(game.columns, 4)
        self.assertEqual(game.pairs_num, 6)
        self.assertEqual(len(game.cards), 12)

    def test_medium_level(self):
        game = Game("Medium")

        self.assertEqual(game.rows, 4)
        self.assertEqual(game.columns, 4)
        self.assertEqual(game.pairs_num, 8)
        self.assertEqual(len(game.cards), 16)

    def test_hard_level(self):
        game = Game("Hard")

        self.assertEqual(game.rows, 4)
        self.assertEqual(game.columns, 6)
        self.assertEqual(game.pairs_num, 12)
        self.assertEqual(len(game.cards), 24)

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            Game("Invalid")

    # ----------------------------------
    # 3. Card distribution tests
    # ----------------------------------

    def test_each_value_has_two_cards(self):
        game = Game("Medium")

        values = [card.value for card in game.cards]

        for value in set(values):
            self.assertEqual(values.count(value), 2)

    # ----------------------------------
    # 4. Initial game tests
    # ----------------------------------

    def test_initial_game_state(self):
        game = self.running_game.game

        self.assertEqual(game.matched_pairs, 0)
        self.assertEqual(game.remaining_pairs, 6)
        self.assertFalse(game.is_game_completed)
        self.assertEqual(self.running_game.attempts, 0)

    # ----------------------------------
    # 5. Card selection tests
    # ----------------------------------

    def test_show_first_card(self):
        response = self.running_game.show_card(0, 0)

        self.assertEqual(response["status"], "First Card")
        self.assertTrue(self.running_game.game.get_card(0, 0).is_showen)

    def test_select_same_card_twice(self):
        self.running_game.show_card(0, 0)

        response = self.running_game.show_card(0, 0)

        self.assertEqual(response, "Card Already Revealed")

    def test_invalid_card_position(self):
        with self.assertRaises((ValueError, IndexError)):
            self.running_game.show_card(10, 10)

    # ----------------------------------
    # 6. Matching and mismatching tests
    # ----------------------------------

    def find_matching_pair(self):
        cards = self.running_game.game.cards

        for i in range(len(cards)):
            for j in range(i + 1, len(cards)):
                if cards[i].value == cards[j].value:
                    return (
                        (i // self.running_game.game.columns,
                         i % self.running_game.game.columns),
                        (j // self.running_game.game.columns,
                         j % self.running_game.game.columns)
                    )

    def find_mismatching_pair(self):
        cards = self.running_game.game.cards

        for i in range(len(cards)):
            for j in range(i + 1, len(cards)):
                if cards[i].value != cards[j].value:
                    return (
                        (i // self.running_game.game.columns,
                         i % self.running_game.game.columns),
                        (j // self.running_game.game.columns,
                         j % self.running_game.game.columns)
                    )

    def test_matching_cards(self):
        first, second = self.find_matching_pair()
        game = self.running_game.game

        game.mark_matched_cards(*first, *second)

        self.assertEqual(game.matched_pairs, 1)
        self.assertEqual(game.remaining_pairs, 5)

    def test_mismatching_cards(self):
        first, second = self.find_mismatching_pair()
        game = self.running_game.game

        self.assertFalse(game.check_match(*first, *second))

    def test_hide_mismatching_cards(self):
        first, second = self.find_mismatching_pair()
        game = self.running_game.game
        card1 = game.get_card(*first)
        card2 = game.get_card(*second)

        card1.show()
        card2.show()
        game.hide_cards(*first, *second)

        self.assertFalse(card1.is_showen)
        self.assertFalse(card2.is_showen)

    # ----------------------------------
    # 7. Complete game test
    # ----------------------------------

    def test_complete_entire_game(self):
        game = self.running_game.game
        pairs = {}

        for index, card in enumerate(game.cards):
            position = (
                index // game.columns,
                index % game.columns
            )

            pairs.setdefault(card.value, []).append(position)

        for positions in pairs.values():
            first, second = positions
            game.mark_matched_cards(*first, *second)

        self.assertTrue(game.is_game_completed)
        self.assertEqual(game.remaining_pairs, 0)
        self.assertEqual(game.matched_pairs, 6)

    # ----------------------------------
    # 8. Timer and score tests
    # ----------------------------------

    def test_timer_starts_after_first_card(self):
        self.assertIsNone(self.running_game.start_time)

        self.running_game.show_card(0, 0)

        self.assertIsNotNone(self.running_game.start_time)
        self.assertGreaterEqual(self.running_game.taken_time, 0)

    def test_initial_score(self):
        self.assertEqual(self.running_game.game_score, 0)

    # ----------------------------------
    # 9. Storage tests
    # ----------------------------------

    def test_save_and_load_result(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "results.json"
            storage = GameStorage(file_path)

            result = GameResult(
                "Marwa", 900, "Medium", 10, 40.5, 8
            )

            storage.save_game_results(result)

            loaded_results = storage.load_game_result()

            self.assertEqual(len(loaded_results), 1)
            self.assertEqual(loaded_results[0].player_name, "Marwa")
            self.assertEqual(loaded_results[0].player_score, 900)

    def test_save_multiple_results(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = GameStorage(Path(folder) / "results.json")

            result1 = GameResult(
                "Marwa", 900, "Medium", 10, 40.5, 8
            )

            result2 = GameResult(
                "Ahmed", 800, "Medium", 12, 50.0, 8
            )

            storage.save_game_results(result1)
            storage.save_game_results(result2)

            results = storage.load_game_result()

            self.assertEqual(len(results), 2)

    def test_leaderboard_order(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = GameStorage(Path(folder) / "results.json")

            results = [
                GameResult("Marwa", 900, "Medium", 10, 40.5, 8),
                GameResult("Ahmed", 900, "Medium", 12, 35.0, 8),
                GameResult("Sara", 800, "Medium", 8, 30.0, 8)
            ]

            for result in results:
                storage.save_game_results(result)

            leaderboard = storage.leaderboard_score("Medium")

            self.assertEqual(leaderboard[0].player_name, "Ahmed")
            self.assertEqual(leaderboard[1].player_name, "Marwa")
            self.assertEqual(leaderboard[2].player_name, "Sara")

    def test_leaderboard_difficulty_filter(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = GameStorage(Path(folder) / "results.json")

            storage.save_game_results(
                GameResult("Marwa", 900, "Medium", 10, 40.5, 8)
            )

            storage.save_game_results(
                GameResult("Ahmed", 700, "Easy", 8, 30.0, 6)
            )

            results = storage.leaderboard_score("Medium")

            self.assertEqual(len(results), 1)
            self.assertEqual(results[0].diff_level, "Medium")


if __name__ == "__main__":
    unittest.main(verbosity=2)
