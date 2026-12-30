"""Command line version of the Memory Match Game, for testing the logic."""
import time

from game import Game
from game_storage import GameStorage
from player import Player
from running_game import RunningGame

LEVELS = list(Game.levels)
DELAY = 1.5

HOW_TO_PLAY = """
Pick a card by typing its row and column, for example: 2 3
Game commands: r = restart, m = main menu, q = quit
Test commands: p = peek at all cards, a = finish automatically
"""


class QuitGame(Exception):
    """The player wants to leave the program."""


def ask(prompt):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        raise QuitGame


def format_time(seconds):
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes:02}:{secs:02}"


def ask_name():
    while True:
        try:
            return Player(ask("Player name: ")).name
        except ValueError as error:
            print(error)


def choose_level():
    while True:
        for number, level in enumerate(LEVELS, 1):
            rows, columns = Game.levels[level]
            print(f"{number}. {level} ({rows} x {columns})")
        choice = ask("Level: ")
        if choice in ("1", "2", "3"):
            return LEVELS[int(choice) - 1]
        print("Please enter 1, 2 or 3.")


def draw(session, reveal=False):
    columns = session.game.columns
    print("\n    " + "".join(f"{c:^5}" for c in range(1, columns + 1)))
    for row in range(session.game.rows):
        cards = session.game.cards[row * columns:(row + 1) * columns]
        print(f"{row + 1:<4}" + "".join(
            f" {c.value}  " if reveal or c.is_shown else " ??  " for c in cards))
    print(f"Time {format_time(session.taken_time)}  "
          f"Attempts {session.attempts}  "
          f"Pairs {session.game.matched_pairs}  "
          f"Left {session.game.remaining_pairs}  Score {session.game_score}")


def pick(session, row, column):
    """Make one move and handle the mismatch delay."""
    result = session.show_card(row, column)
    status = result["status"] if isinstance(result, dict) else result
    print("->", status)
    if status == "mismatch":
        draw(session)
        time.sleep(DELAY)
        session.hide_mismatch_cards()


def auto_finish(session):
    """Test helper: match every remaining pair using the normal moves."""
    positions = {}
    for index, card in enumerate(session.game.cards):
        if not card.is_matched:
            place = divmod(index, session.game.columns)
            positions.setdefault(card.value, []).append(place)

    # finish a pair that is already half open first
    pairs = sorted(positions.values(),
                   key=lambda p: session.selected_card1 not in p)
    for pair in pairs:
        for place in pair:
            if place != session.selected_card1:
                pick(session, *place)


def play(session):
    """Play one game. Return False if the player goes back to the menu."""
    while not session.game_completed:
        draw(session)
        command = ask("> ").lower()

        if command == "q":
            raise QuitGame
        if command == "m":
            return False
        if command == "r":
            session.restart()
            print("Game restarted.")
        elif command == "p":
            draw(session, reveal=True)
        elif command == "a":
            auto_finish(session)
        else:
            try:
                row, column = (int(x) - 1 for x in command.split())
                pick(session, row, column)
            except ValueError:
                print("Enter two numbers, for example: 2 3")
            except IndexError:
                print("That position is outside the board.")
    return True


def show_completion(session, storage):
    result = session.final_result
    draw(session)
    print("\nCongratulations!")
    print(f"Player: {result.player}\nDifficulty: {result.diff_level}")
    print(f"Attempts: {result.attempts}")
    print(f"Time: {format_time(result.taken_time)}\nScore: {result.score}")
    print("Extra move after the end ->", session.show_card(0, 0))
    try:
        storage.save_game_results(result)
        print("Result saved.")
    except (OSError, RuntimeError) as error:
        print(f"Could not save: {error}")


def new_game(storage):
    session = RunningGame(ask_name(), choose_level())
    while play(session):
        show_completion(session, storage)
        if ask("Play again? (y/n): ").lower() != "y":
            break
        session.restart()


def show_leaderboard(storage):
    level = choose_level()
    try:
        results = storage.leaderboard_score(level)
    except (OSError, RuntimeError) as error:
        print(f"Could not read the scores: {error}")
        return

    print(f"\nLeaderboard / {level}")
    if not results:
        print("No completed games yet.")
        return
    print(f"{'Rank':<6}{'Player':<17}{'Attempts':<10}{'Time':<7}Score")
    for rank, r in enumerate(results[:10], 1):
        print(f"{rank:<6}{r.player:<17}{r.attempts:<10}"
              f"{format_time(r.taken_time):<7}{r.score}")


def main():
    storage = GameStorage()
    try:
        while True:
            print("\n=== Memory Match ===")
            print("1. New game\n2. Leaderboard\n3. How to play\n4. Exit")
            choice = ask("Choose: ")
            if choice == "1":
                new_game(storage)
            elif choice == "2":
                show_leaderboard(storage)
            elif choice == "3":
                print(HOW_TO_PLAY)
            elif choice == "4":
                break
            else:
                print("Please choose 1-4.")
    except QuitGame:
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()