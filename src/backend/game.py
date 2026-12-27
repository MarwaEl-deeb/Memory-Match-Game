from card import Card
import random

class Game:
    values = [
        "🍓", "🥐", "🍌", "🥨","🍃", "🫐",
        "🍀", "🥥","🍄", "🍒", "🌮", "🍇"
        ]
    
    
    levels = {
        "Easy": (3, 4),
        "Medium": (4, 4),
        "Hard": (4, 6)
    }


    def __init__(self, level):
        if level not in self.levels:
            raise ValueError("Invalid level. Choose from Easy, Medium, or Hard.")

        self.level = level
        self.rows, self.columns = self.levels[level]
        self.pairs_num = (self.rows * self.columns) // 2
        self.matched_pairs = 0
        self.remaining_pairs = self.pairs_num
        self.is_game_completed = False
        self.cards = []
        self.__create_cards()

    def __create_cards(self):
        card_values = self.values[: self.pairs_num] * 2
        random.shuffle(card_values)

        self.cards = [Card(value) for value in card_values]

    def get_card(self, row, column):
        if not isinstance(row, int) or not isinstance(column, int):
            raise ValueError("Card position must be integers.")

        if row < 0 or row >= self.rows or column < 0 or column >= self.columns:
            raise IndexError("Invalid card position.")

        return self.cards[row * self.columns + column]

    def hide_cards(self, row1, column1, row2, column2):
        card1 = self.get_card(row1, column1)
        card2 = self.get_card(row2, column2)
        card1.hide()
        card2.hide()

    def mark_matched_cards(self, row1, column1, row2, column2):
        card1 = self.get_card(row1, column1)
        card2 = self.get_card(row2, column2)

        if card1.is_matched or card2.is_matched:
            raise ValueError("One or both cards are already matched")

        if not self.check_match(row1, column1, row2, column2):
            raise ValueError("The selected cards don't match")
        
        card1.match()
        card2.match()
        self.matched_pairs += 1
        self.remaining_pairs -= 1

        if self.remaining_pairs == 0:
            self.is_game_completed = True


    def check_match(self, row1, column1, row2, column2):
        card1 = self.get_card(row1, column1)
        card2 = self.get_card(row2, column2)

        return True if card1.value == card2.value else False
