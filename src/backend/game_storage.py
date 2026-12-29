from game_result import GameResult
import os
import json
from pathlib import Path

class GameStorage:
    def __init__(self, f_path = "src/backend/data/results.json"):
            self.f_path = Path(f_path)
    
    def load_game_result(self):
        if not self.f_path.exists():
            return []

        try:
            with self.f_path.open("r", encoding="utf-8") as f:
                data = json.load(f)

            results = []
            for item in data:
                result = GameResult(
                    item["player"],
                    item["score"],
                    item["diff_level"],
                    item["attempts"],
                    item["taken_time"],
                    item["matched_pairs"]
                )
                results.append(result)

            return results
        except (json.JSONDecodeError, FileNotFoundError, TypeError, ValueError) as error:
            raise RuntimeError(f"Failed to load game results from {self.f_path}: {error}")


    def save_game_results(self, result):
        if not isinstance(result, GameResult):
            raise TypeError("Result must be an instance of GameResult")

        results = self.load_game_result()
        results.append(result)
        data = []

        for item in results:
            data.append({
                "player": item.player_name,
                "score": item.player_score,
                "diff_level": item.diff_level,
                "attempts": item.attempts,
                "taken_time": item.taken_time,
                "matched_pairs": item.matched_pairs
            })
        with self.f_path.open("w", encoding="utf-8") as f:
            json.dump(data, f)

    def leaderboard_score(self, diffulculty=None):
        results = self.load_game_result()
        if diffulculty is not None:
            results = [result for result in results if result.diff_level == diffulculty]


        results.sort(key=lambda x: (-x.player_score, x.taken_time, x.attempts))

        return results
