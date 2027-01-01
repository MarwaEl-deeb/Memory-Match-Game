"""The game setup screen: player name and difficulty."""
from pathlib import Path
import sys
import tkinter as tk

import theme
from widgets import (RoundButton, draw_accent_line, draw_rounded_panel,
                     draw_screen_panel)


sys.path.append(str(Path(__file__).parent.parent / "backend"))
from game import Game
from player import Player


class SetupScreen(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=theme.BACKGROUND)
        self.app = app
        self.level = next(iter(Game.levels))
        self.level_cards = {}

        self.canvas = tk.Canvas(self, width=420, height=500,
                                bg=theme.BACKGROUND, highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.draw_card()
        self.draw_name_box()
        self.draw_levels()
        self.draw_buttons()

    def draw_text(self, x, y, text, font, color):
        # anchor="w" means x is the left edge of the text
        return self.canvas.create_text(x, y, text=text, font=font,
                                       fill=color, anchor="w")

    def draw_card(self):
        draw_screen_panel(self.canvas, 420, 500, header_bottom=76)
        self.draw_text(32, 40, "Game setup", theme.HEADER_FONT, theme.TEXT)
        draw_accent_line(self.canvas, 40, 84, 380, width=3)
        
    def draw_name_box(self):
        self.draw_text(40, 104, "Player name", theme.SMALL_FONT, theme.MUTED)
        self.name_border = draw_rounded_panel(
            self.canvas, 40, 118, 380, 170, 14, theme.BUTTON,
            outline=theme.BORDER, width=2)

        self.name_entry = tk.Entry(
            self.canvas, font=theme.BUTTON_FONT, bg=theme.BUTTON,
            fg=theme.TEXT, insertbackground=theme.TEXT, relief="flat",
            highlightthickness=0)
        self.canvas.create_window(210, 144, window=self.name_entry, width=300)
        self.name_entry.bind("<Return>", lambda event: self.start())
        self.name_entry.bind("<FocusIn>",
                             lambda event: self.canvas.itemconfig(
                                 self.name_border, outline=theme.ACCENT))
        self.name_entry.bind("<FocusOut>",
                             lambda event: self.canvas.itemconfig(
                                 self.name_border, outline=theme.BORDER))
        self.name_entry.focus_set()

        self.error = self.draw_text(40, 186, "", theme.SMALL_FONT,
                                    theme.CARD_FACE)

    def draw_levels(self):
        self.draw_text(40, 208, "Choose Difficulty", theme.SMALL_FONT,
                       theme.MUTED)

        for index, (level, (rows, columns)) in enumerate(Game.levels.items()):
            left = 40 + index * 118
            right = left + 104
            tag = f"difficulty-{level}"
            shape = draw_rounded_panel(
                self.canvas, left, 224, right, 334, 16, theme.BUTTON,
                outline=theme.BORDER, width=2, tags=tag)
            title = self.canvas.create_text(
                (left + right) / 2, 252, text=level,
                font=theme.BUTTON_FONT, fill=theme.TEXT, anchor="center",
                tags=tag)
            self.canvas.create_text(
                (left + right) / 2, 282, text=f"{rows} x {columns}",
                font=("Segoe UI", 18, "bold"), fill=theme.ACCENT,
                anchor="center", tags=tag)
            pair_text = self.canvas.create_text(
                (left + right) / 2, 308,
                text=f"{rows * columns // 2} pairs",
                font=theme.SMALL_FONT, fill=theme.MUTED, anchor="center",
                tags=tag)

            self.level_cards[level] = (shape, title, pair_text)
            self.canvas.tag_bind(
                tag, "<Button-1>",
                lambda event, name=level: self.select_level(name))
            self.canvas.tag_bind(
                tag, "<Enter>",
                lambda event, name=level: self.hover_level(name, True))
            self.canvas.tag_bind(
                tag, "<Leave>",
                lambda event, name=level: self.hover_level(name, False))

        self.select_level(self.level)

    def select_level(self, level):
        self.level = level
        for name, (shape, title, pairs) in self.level_cards.items():
            active = name == level
            self.canvas.itemconfig(
                shape,
                fill=theme.HEADER if active else theme.BUTTON,
                outline=theme.ACCENT if active else theme.BORDER)
            self.canvas.itemconfig(title,
                                   fill=theme.ACCENT if active else theme.TEXT)
            self.canvas.itemconfig(pairs,
                                   fill=theme.TEXT if active else theme.MUTED)

    def hover_level(self, level, entering):
        if level == self.level:
            return
        shape = self.level_cards[level][0]
        self.canvas.itemconfig(
            shape,
            fill=theme.HEADER if entering else theme.BUTTON,
            outline=theme.ACCENT if entering else theme.BORDER)

    def draw_buttons(self):
        start = RoundButton(self.canvas, "Start game", self.start,
                            primary=True, width=340)
        back = RoundButton(self.canvas, "Back", self.app.show_main_menu,
                           width=340)
        self.canvas.create_window(210, 374, window=start)
        self.canvas.create_window(210, 432, window=back)

    def start(self):
        try:
            player = Player(self.name_entry.get().strip())
        except ValueError as e:
            self.canvas.itemconfig(self.error, text=str(e))
            return
        self.canvas.itemconfig(self.error, text="")
        self.app.start_game(player.name, self.level)