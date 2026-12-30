class GameResult:
    def __init__(self, player, player_score, diff_level, attempts, taken_time, matched_pairs):
        self.player = player
        self.score = player_score
        self.diff_level = diff_level
        self.attempts = attempts
        self.taken_time = taken_time
        self.matched_pairs = matched_pairs
