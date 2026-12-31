import tkinter as tk
from tkinter import messagebox

import theme
from main_menu import MainMenu

HELP_TEXT = (
    "Click two cards to turn them over.\n"
    "If they match, they stay open. If not, they hide again.\n\n"
    "Find all the pairs with few attempts and little time.")


class MemoryMatchApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Memory Match")
        self.geometry("520x640")
        self.minsize(460, 580)
        self.configure(bg=theme.BACKGROUND)
        self.bind("<Escape>", lambda event: self.exit_game())
        self.protocol("WM_DELETE_WINDOW", self.exit_game)

        self._screen = None
        self.show_main_menu()

    def show_screen(self, screen_class):
        """Replace the current screen with a new one."""
        if self._screen is not None:
            self._screen.destroy()
        self._screen = screen_class(self, self)
        self._screen.pack(fill="both", expand=True)

    def show_main_menu(self):
        self.show_screen(MainMenu)

    def new_game(self):
        messagebox.showinfo("New game", "This screen is coming later.")

    def start_game(self, name, level):
        # TODO: connect backend and open the game board
        messagebox.showinfo("Start game", f"{name} - {level}")

    def show_leaderboard(self):
        messagebox.showinfo("Leaderboard", "This screen is coming later.")

    def show_help(self):
        messagebox.showinfo("How to play", HELP_TEXT)

    def exit_game(self):
        if messagebox.askyesno("Exit", "Do you want to close the game?"):
            self.destroy()


if __name__ == "__main__":
    MemoryMatchApp().mainloop()