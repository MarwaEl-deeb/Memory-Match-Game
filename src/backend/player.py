class Player:
    NAME_MAX_LEN = 15
    def __init__(self, name):
        self._name = self.validate_name(name)

    @property 
    def name(self):
        return self._name
    
    @classmethod
    def validate_name(cls, name):
        if not isinstance(name, str):
           raise TypeError("Player name must be text")
        name = name.strip()

        if not name:
              raise ValueError("Player name cannot be empty")

        if len(name) > cls.NAME_MAX_LEN:
           raise ValueError("Player name can't be that long")

        for ch in name:
            if not (ch != ' ' or ch.isalnum()) and not name.isprintable():
                raise ValueError("Player name can only contain letters, numbers, and spaces")

        if not any(ch.isalpha() for ch in name):
            raise ValueError("Player name must have at least one charachter")
  
        return name

name = input()
player = Player(name)
print(name)