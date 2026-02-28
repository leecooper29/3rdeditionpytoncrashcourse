class GameStats:
    """Track statisics for alien invasion"""

    def __init__(self, ai_game):
        """initialize statistics"""
        self.settings = ai_game.settings
        self.reset_status()
        #high score should never reset
        self.high_score = 0
        pass

    def reset_status(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
