from game import Game
import time
from game_result import GameResult
from player import Player
class RunningGame:

    points = {
        "Easy": 100,
        "Medium": 200,
        "Hard": 300
    }

    def __init__(self, player_name, diff_level):
        self.player = Player(player_name)
        self.diff_level = diff_level
        self.restart()

    def restart(self):
        self.attempts = 0
        self.start_time = None
        self.end_time = None
        self.selected_card1 = None
        self.selected_card2 = None
        self.mismatch_pair = None
        self.final_result = None
        self.game = Game(self.diff_level)


    @property
    def game_completed(self):
        return self.game.is_game_completed

    def show_card(self, row, column):
        if self.game_completed:
            return "Game Completed"

        if  self.mismatch_pair:
            return "Wait For Mismatch Cards to Hide"

        card = self.game.get_card(row, column)
        if card.is_shown:
            return "Card Already Revealed"

        if card.is_matched:
            return "Card Already Matched"

        if self.start_time is None:
            self.start_time = time.monotonic()

        card.show()

        if self.selected_card1 is None:
            self.selected_card1 = (row, column)

            return {"status": "First Card", "attempts": self.attempts, "matched_pairs": self.game.matched_pairs}

        self.selected_card2 = (row, column)
        self.attempts += 1
        row1, col1 = self.selected_card1
        row2, col2 = self.selected_card2

        if self.game.check_match(row1, col1, row2, col2):
            self.game.mark_matched_cards(row1, col1, row2, col2)
            self.selected_card1 = None
            self.selected_card2 = None
            if self.game.is_game_completed:
                self.end_time = time.monotonic()
                self.game_completed = True

                self.final_result = GameResult(
                    self.player, self.game_score, self.diff_level, self.attempts, 
                    self.taken_time, self.game.matched_pairs)

                return {"status": "game_completed", "result": self.final_result, "attempts": self.attempts, "matched_pairs": self.game.matched_pairs
                }

            return  {"status": "match", "attempts": self.attempts, "matched_pairs": self.game.matched_pairs}


        self.mismatch_pair = True
        return {"status": "mismatch", "attempts": self.attempts, "matched_pairs": self.game.matched_pairs}
    

    def hide_mismatch_cards(self):
        if not self.mismatch_pair:
            return False

        row1, col1 = self.selected_card1
        row2, col2 = self.selected_card2
        self.game.hide_cards(row1, col1, row2, col2)

        self.selected_card1 = None
        self.selected_card2 = None
        self.mismatch_pair = False

        return True


    @property
    def taken_time(self):
        if self.start_time is None:
            return 0.0

        end = self.end_time if self.end_time is not None else time.monotonic()
        return round(end - self.start_time, 2)

    @property
    def game_score(self):
        if self.attempts == 0:
            return 0

        correct_attemps_points = self.game.pairs_num * self.points[self.diff_level]
        efficiency = self.game.pairs_num / self.attempts
        time_penalty = self.taken_time / 10
        score = round(correct_attemps_points * efficiency - time_penalty)
        return max(0, score)


    def _finish_game(self):
        if not self.game_completed:
            raise RuntimeError("Game can't be finished before all cards matched.")

        self.end_time = time.monotonic()
        self.final_result = GameResult(
                    self.player, self.game_score, self.diff_level, self.attempts, 
                    self.taken_time, self.game.matched_pairs)
        

    
    def game_data(self):
        return {
            "player_name": self.player.name,
            "attempts": self.attempts,
            "matched_pairs": self.game.matched_pairs,
            "taken_time": self.taken_time,
            "game_score": self.game_score,
            "difficulty_level": self.diff_level,
            "game_completed": self.game_completed,
            "mismatch_pair": self.mismatch_pair,
            "remaining_pairs": self.game.remaining_pairs,
            "cards": [
                {
                    "value": card.value if card.is_shown else None,
                    "row": ind // self.game.columns,
                    "column": ind % self.game.columns,
                    "is_matched": card.is_matched,
                    "is_shown": card.is_shown
                }
                for ind, card in enumerate(self.game.cards)
            ]
        }

    
    