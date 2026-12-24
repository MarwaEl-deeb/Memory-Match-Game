class RunningGame:
    def __init__(self, player_name, diff_level):
        self.player = player_name
        self.diff_level = diff_level
        self.attepts = 0
        self.matched_pairs = 0
        self.start_time = None
        self.game_completed = False