class Card:
    def __init__(self, value):
        self.value = value
        self.is_matched = False
        self.is_showen = False


    def match(self):
        self.is_matched = True
        self.is_showen = True

    def show(self):
        if self.is_showen or self.is_matched:
            return False

        self.is_showen = True
        return True

    def hide(self):
        if self.is_matched:
            return

        self.is_showen = False
