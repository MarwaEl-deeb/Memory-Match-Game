from game_result import GameResult
import json
from pathlib import Path

class GameStorage:
    def __init__(self):
            self.f_path = Path(Path(__file__).parent / "data" / "results.json")
    
    def load_game_result(self):
        if not self.f_path.exists():
            return []

        try:
            with self.f_path.open("r", encoding="utf-8") as f:
                data = f.read()

            if not data.strip():
                return []

            results = []
            for item in json.loads(data):
                result = GameResult(item["player"], item["score"], item["diff_level"], item["attempts"], item["taken_time"], item["matched_pairs"])

                nums = (result.score, result.attempts, result.taken_time, result.matched_pairs)
                
                for i in nums:
                    if not isinstance(i, (int, float)):
                        raise TypeError ("Invalid Score Value")
                results.append(result)

            return results

        except (KeyError, TypeError, ValueError) as error:
            raise RuntimeError(
                f"Failed to load game results from {self.f_path}: {error}"
            ) from error



    def save_game_results(self, result):
        if not isinstance(result, GameResult):
            raise TypeError("Result must be an instance of GameResult")

        results = self.load_game_result()
        results.append(result)
        data = []

        for item in results:
            data.append({
                "player": item.player,
                "score": item.score, 
                "diff_level": item.diff_level,
                "attempts": item.attempts,
                "taken_time": item.taken_time,
                "matched_pairs": item.matched_pairs
            })

        self.f_path.parent.mkdir(parents=True, exist_ok=True)
        with self.f_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)



    def leaderboard_score(self, difficulty):

        results = self.load_game_result()
        if difficulty is not None:
            results = [result for result in results if result.diff_level == difficulty]

        results.sort(key=lambda x: (-x.score, x.taken_time, x.attempts))

        return results