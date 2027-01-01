import tkinter as tk
from tkinter import messagebox
import sys
from pathlib import Path
from tkinter import messagebox

sys.path.append(str(Path(__file__).parent / "backend"))

import theme
from widgets import (RoundButton, draw_accent_line, draw_rounded_panel,
                     draw_screen_panel)
from game_storage import GameStorage
from game import Game


# column titles with their x position and alignment
COLUMNS = (("Rank", 36, "w"), ("Player", 92, "w"), ("Attempts", 300, "e"),
           ("Time", 370, "e"), ("Score", 444, "e"))


class LeaderboardScreen(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=theme.BACKGROUND)
        self.storage = GameStorage()
        self.tabs = {}     # level -> (tab shape, tab text)

        self.canvas = tk.Canvas(self, width=480, height=580,
                                bg=theme.BACKGROUND, highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.draw_card()
        self.draw_tabs()
        self.draw_column_titles()
        self.draw_rows_view()

        menu = RoundButton(self.canvas, "Main menu", app.show_main_menu,
                           primary=True, width=340)
        self.canvas.create_window(240, 532, window=menu)
        self.show_level("Easy")

    def add_text(self, x, y, text, font, color=theme.TEXT, anchor="w",
                 tags=""):
        return self.canvas.create_text(x, y, text=text, font=font, fill=color,
                                       anchor=anchor, tags=tags)

    def draw_card(self):
        draw_screen_panel(self.canvas, 480, 580, header_bottom=72)
        self.add_text(32, 38, "Leaderboard", theme.HEADER_FONT)
        draw_accent_line(self.canvas, 30, 79, 450, width=3)

    def draw_tabs(self):
        x = 30
        for level in Game.levels:
            shape = draw_rounded_panel(
                self.canvas, x, 90, x + 134, 130, 14, "", tags=level)
            label = self.add_text(x + 67, 110, level, theme.BUTTON_FONT,
                                  anchor="center", tags=level)
            self.tabs[level] = (shape, label)
            self.canvas.tag_bind(
                level, "<Button-1>",
                lambda event, name=level: self.show_level(name))
            x += 143

    def draw_column_titles(self):
        for title, x, anchor in COLUMNS:
            self.add_text(x, 160, title, theme.SMALL_FONT, theme.MUTED, anchor)
        self.canvas.create_line(30, 176, 450, 176, fill=theme.BORDER)

    def draw_rows_view(self):
        self.rows_canvas = tk.Canvas(
            self.canvas, width=420, height=306, bg=theme.PANEL,
            highlightthickness=0, yscrollincrement=29)
        self.rows_scrollbar = tk.Scrollbar(
            self.canvas, orient="vertical", command=self.rows_canvas.yview,
            bg=theme.HEADER, activebackground=theme.ACCENT,
            troughcolor=theme.BACKGROUND, relief="flat", bd=0,
            highlightthickness=0, width=12)
        self.rows_canvas.configure(yscrollcommand=self.rows_scrollbar.set)
        self.rows_window = self.canvas.create_window(
            30, 180, window=self.rows_canvas, anchor="nw")
        self.scrollbar_window = self.canvas.create_window(
            450, 180, window=self.rows_scrollbar, anchor="nw", height=306)
        self.rows_canvas.bind("<MouseWheel>", self.scroll_rows)

    def scroll_rows(self, event):
        self.rows_canvas.yview_scroll(int(-event.delta / 120), "units")

    def show_level(self, level):
        """Highlight the tab and show the scores of that level."""
        for name, (shape, label) in self.tabs.items():
            active = name == level
            self.canvas.itemconfig(
                shape, fill=theme.ACCENT if active else theme.HEADER)
            self.canvas.itemconfig(
                label, fill=theme.BACKGROUND if active else theme.TEXT)
        self.show_rows(self.load_rows(level))

    def load_rows(self, level):
        """Return (player, attempts, time, score) rows, best first."""
        try:
            results = self.storage.leaderboard_score(level)
        except (OSError, RuntimeError) as error:
            messagebox.showerror("Leaderboard", str(error))
            return []

        rows = []
        for result in results:
            minutes, seconds = divmod(int(result.taken_time), 60)
            rows.append((result.player, result.attempts,
                         f"{minutes:02}:{seconds:02}", result.score))
        return rows

    def show_rows(self, rows):
        self.rows_canvas.delete("row")
        self.rows_canvas.yview_moveto(0)
        if not rows:
            self.rows_canvas.create_text(
                210, 50, text="No completed games yet.",
                font=theme.SMALL_FONT, fill=theme.MUTED, anchor="center",
                tags="row")
            self.rows_canvas.configure(scrollregion=(0, 0, 420, 306))
            self.canvas.itemconfigure(self.scrollbar_window, state="hidden")
            return

        y = 20
        for rank, row in enumerate(rows, start=1):
            values = (rank, *row)
            color = theme.ACCENT if rank == 1 else theme.TEXT
            for value, (_, x, anchor) in zip(values, COLUMNS):
                self.rows_canvas.create_text(
                    x - 30, y, text=value, font=theme.SMALL_FONT,
                    fill=color, anchor=anchor, tags="row")
            y += 29
        self.rows_canvas.configure(
            scrollregion=self.rows_canvas.bbox("all"))
        self.canvas.itemconfigure(
            self.scrollbar_window,
            state="normal" if len(rows) > 10 else "hidden")