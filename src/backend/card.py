class Card:

    def __init__(self, value):
        self._value = value
        self._is_matched = False
        self._is_shown = False

    @property
    def value(self):
        return self._value


    @property
    def is_matched(self):
        return self._is_matched

    @property 
    def is_shown(self):
        return self._is_shown

    def match(self):
        self._is_matched = True
        self._is_shown = True

    def show(self):
        if self._is_shown or self._is_matched:
            return False

        self._is_shown = True
        return True

    def hide(self):
        if not self._is_matched:
            self._is_shown = False
