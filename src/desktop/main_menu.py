import tkinter as tk

import theme
from widgets import RoundButton, round_rect


class MainMenu(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=theme.BACKGROUND)

        canvas = tk.Canvas(self, width=420, height=386, bg=theme.BACKGROUND,
                           highlightthickness=0)
        canvas.place(relx=0.5, rely=0.5, anchor="center")

        # rounded panel, then rounded header on top of it
        canvas.create_polygon(
            round_rect(2, 2, 418, 384, 22), smooth=True,
            fill=theme.PANEL, outline=theme.BORDER)
        
        canvas.create_polygon(
            round_rect(4, 4, 416, 100, 20), smooth=True, fill=theme.HEADER)

        canvas.create_text(210, 40, text="Memory Match",
                           font=theme.TITLE_FONT, fill=theme.TEXT)
        canvas.create_text(210, 76, text="Flip, remember, match.",
                           font=theme.SMALL_FONT, fill=theme.MUTED)
        canvas.create_line(40, 108, 380, 108, fill=theme.ACCENT, width=3,
                           capstyle="round")

        buttons = (
            ("New game", app.new_game, True),
            ("Leaderboard", app.show_leaderboard, False),
            ("How to play", app.show_help, False),
            ("Exit", app.exit_game, False),
        )
        y = 156
        for text, command, primary in buttons:
            button = RoundButton(canvas, text, command, primary)
            canvas.create_window(210, y, window=button)
            if primary:
                button.focus_set()
            y += 58