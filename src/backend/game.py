import random
from card import Card

class Game:

    values = (
        "🍓", "🥐", "🍌", "🥨","🍃", "🫐",
        "🍀", "🥥","🍄", "🍒", "🌮", "🍇"
    )
    
    
    levels = {
        "Easy": (3, 4),
        "Medium": (4, 4),
        "Hard": (4, 6)
    }


    def __init__(self, level):
        if level not in self.levels:
            raise ValueError("Invalid level, Choose from [Easy, Medium, or Hard]")

        self.level = level
        self.rows, self.columns = self.levels[level]
        self.pairs_num = (self.rows * self.columns) // 2
        self._matched_pairs = 0
        self._cards = self.__create_cards()
        #self.remaining_pairs = self.pairs_num
        #self.is_game_completed = False

    def __create_cards(self):
        card_values = list(self.values[: self.pairs_num] * 2)
        random.shuffle(card_values)

        return [Card(value) for value in card_values]
    

    @property
    def cards(self):
        return tuple(self._cards)

    @property
    def matched_pairs(self):
        return self._matched_pairs

    @property 
    def remaining_pairs(self):
        return self.pairs_num - self._matched_pairs

    @property
    def is_game_completed(self):
        return self.remaining_pairs == 0
    
    def get_card(self, row, column):
        if not isinstance(row, int) or not isinstance(column, int):
            raise ValueError("Card position must be integers")

        if (row < 0 or row >= self.rows) or (column < 0 or column >= self.columns):
            raise IndexError("Invalid card position22")

        return self._cards[row * self.columns + column]

    def hide_cards(self, row1, column1, row2, column2):
        self.get_card(row1, column1).hide()
        self.get_card(row2, column2).hide()

    def mark_matched_cards(self, row1, column1, row2, column2):
        card1 = self.get_card(row1, column1)
        card2 = self.get_card(row2, column2)

        if card1.is_matched or card2.is_matched:
            raise ValueError("One or both cards are already matched")

        if not self.check_match(row1, column1, row2, column2):
            raise ValueError("The selected cards don't match")
        
        card1.match()
        card2.match()
        self._matched_pairs += 1


    def check_match(self, row1, column1, row2, column2):
        card1 = self.get_card(row1, column1)
        card2 = self.get_card(row2, column2)
        if card1 is card2:
            raise ValueError("Choose two different cards.")
        
        return True if card1.value == card2.value else False


arr = (1, 2, 3)
print(arr[2])