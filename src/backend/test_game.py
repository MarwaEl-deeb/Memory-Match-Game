
from player import Player
from running_game import RunningGame


# Create a player
player = Player("Marwa")

# Start a new game
running_game = RunningGame(player, "Medium")


def print_game_state():
    state = running_game.game_data()
    state["cards"] = [
        {key: value for key, value in card.items() if key != "value"}
        for card in state["cards"]
    ]
    print(state)


print("Player:", player.name)
print("Difficulty:", running_game.diff_level)
print("Total cards:", len(running_game.game.cards))

print("\nInitial game state:")
print_game_state()


# Reveal the first card (row 0, column 0)
response = running_game.show_card(0, 0)
print("\nFirst selection:", response)

print("\nUpdated game state:")
print_game_state()
