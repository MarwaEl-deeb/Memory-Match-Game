class Player:
    def __init__(self, name):
        self.name = self.validate_name(name)

    def validate_name(self, name):
       if not isinstance(name, str):
           raise TypeError("Player name must be text")
       name = name.strip()

       if not name:
              raise ValueError("Player name cannot be empty")

       return name

    def get_name(self):
        return self.name