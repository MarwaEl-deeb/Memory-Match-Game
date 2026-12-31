"""The game setup screen: player name and difficulty."""
from os import name
from pathlib import Path
import tkinter as tk
import sys
from pathlib import Path
import theme
from widgets import RoundButton, round_rect


sys.path.append(str(Path(__file__).parent.parent / "backend"))
from player import Player

LEVELS = ("Easy", "Medium", "Hard")


class SetupScreen(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=theme.BACKGROUND)
        self.app = app
        self.level = "Medium"      # the selected difficulty
        self.dots = {}             # the inner dot of each radio circle

        # everything is drawn on one canvas, centered in the window
        self.canvas = tk.Canvas(self, width=420, height=500,
                                bg=theme.BACKGROUND, highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.draw_card()
        self.draw_name_box()
        self.draw_levels()
        self.draw_buttons()

    def draw_box(self, x1, y1, x2, y2, radius, fill, outline=""):
        self.canvas.create_polygon(
            round_rect(x1, y1, x2, y2, radius), smooth=True,
            fill=fill, outline=outline)

    def draw_text(self, x, y, text, font, color):
        # anchor="w" means x is the left edge of the text
        return self.canvas.create_text(x, y, text=text, font=font,
                                       fill=color, anchor="w")

    def draw_card(self):
        self.draw_box(2, 2, 418, 498, 22, theme.PANEL, theme.BORDER)
        self.draw_box(4, 4, 416, 76, 20, theme.HEADER)
        self.draw_text(32, 40, "Game setup", theme.HEADER_FONT, theme.TEXT)

    def draw_name_box(self):
        self.draw_text(40, 108, "Player name", theme.SMALL_FONT, theme.MUTED)
        self.draw_box(40, 126, 380, 178, 14, theme.BACKGROUND, theme.BORDER)

        self.name_entry = tk.Entry(
            self.canvas, font=theme.BUTTON_FONT, bg=theme.BACKGROUND,
            fg=theme.TEXT, insertbackground=theme.TEXT, relief="flat",
            highlightthickness=0)
        self.canvas.create_window(210, 152, window=self.name_entry, width=312)
        self.name_entry.bind("<Return>", lambda event: self.start())
        self.name_entry.focus_set()

        self.error = self.draw_text(40, 192, "", theme.SMALL_FONT,
                                    theme.CARD_FACE)

    def draw_levels(self):
        self.draw_text(40, 216, "Difficulty level", theme.SMALL_FONT,
                       theme.MUTED)
        y = 250
        for level in LEVELS:
            # the tag lets the circle and the text share one click
            self.canvas.create_oval(42, y - 11, 64, y + 11, width=2,
                                    outline=theme.BORDER,
                                    fill=theme.BACKGROUND, tags=level)
            self.dots[level] = self.canvas.create_oval(
                48, y - 5, 58, y + 5, outline="", tags=level)
            self.canvas.create_text(
                80, y, text=level, font=theme.BUTTON_FONT, fill=theme.TEXT,
                anchor="w", tags=level)
            self.canvas.tag_bind(
                level, "<Button-1>",
                lambda event, name=level: self.select_level(name))
            y += 36
        self.select_level(self.level)

    def select_level(self, level):
        self.level = level
        for name, dot in self.dots.items():
            color = theme.ACCENT if name == level else ""
            self.canvas.itemconfig(dot, fill=color)

    def draw_buttons(self):
        start = RoundButton(self.canvas, "Start game", self.start,
                            primary=True, width=340)
        back = RoundButton(self.canvas, "Back", self.app.show_main_menu,
                           width=340)
        self.canvas.create_window(210, 390, window=start)
        self.canvas.create_window(210, 448, window=back)

    def start(self):
        # TODO: connect backend (validate the name with Player)
        try:
            player = Player(self.name_entry.get().strip())
        except ValueError as e:
            self.canvas.itemconfig(self.error, text=str(e))
            return
        if not player.name:
            self.canvas.itemconfig(self.error, text="Enter your name to start.")
            return
        self.canvas.itemconfig(self.error, text="")
        self.app.start_game(player.name, self.level)