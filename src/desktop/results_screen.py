"""The results screen shown after a completed game (GUI only)."""
import tkinter as tk

import theme
from widgets import RoundButton, draw_rounded_panel, draw_screen_panel

class ResultsScreen(tk.Frame):
    def __init__(self, parent, app, result):
        super().__init__(parent, bg=theme.BACKGROUND)

        self.canvas = tk.Canvas(self, width=420, height=590,
                                bg=theme.BACKGROUND, highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.draw_card()
        self.draw_score(result["score"])
        self.draw_details(result)
        self.draw_buttons(app)

    def draw_card(self):
        draw_screen_panel(self.canvas, 420, 590, header_bottom=72)
        self.add_text(32, 38, "ROUND COMPLETE", theme.HEADER_FONT, anchor="w")

    def add_text(self, x, y, text, font, color=theme.TEXT, anchor="center"):
        self.canvas.create_text(x, y, text=text, font=font, fill=color,
                                anchor=anchor)

    def draw_score(self, score):
        self.add_text(210, 105, "Congratulations!", theme.TITLE_FONT)
        draw_rounded_panel(
            self.canvas, 28, 136, 392, 260, 18, theme.HEADER,
            outline=theme.BORDER)
        self.add_text(210, 164, "FINAL SCORE", theme.SMALL_FONT, theme.MUTED)
        self.add_text(
            210, 211, f"{score:,}", ("Segoe UI", 40, "bold"), theme.ACCENT)

    def draw_details(self, result):
        stats = (("ATTEMPTS", result["attempts"]),
                 ("TIME", result["time"]), ("PAIRS", result["pairs"]))
        for index, (label, value) in enumerate(stats):
            left = 28 + index * 122
            draw_rounded_panel(
                self.canvas, left, 278, left + 114, 366, 12, theme.BUTTON,
                outline=theme.BORDER)
            self.add_text(left + 57, 302, label, theme.SMALL_FONT, theme.MUTED)
            self.add_text(left + 57, 337, value, theme.BUTTON_FONT)

        draw_rounded_panel(
            self.canvas, 28, 374, 392, 423, 12, theme.BUTTON,
            outline=theme.BORDER)
        self.add_text(44, 384, "PLAYER", theme.SMALL_FONT, theme.MUTED, "w")
        self.add_text(376, 384, result["player"], theme.BUTTON_FONT, anchor="e")
        self.canvas.create_line(44, 398, 376, 398, fill=theme.BORDER)
        self.add_text(44, 412, "DIFFICULTY", theme.SMALL_FONT,
                      theme.MUTED, "w")
        self.add_text(376, 412, result["level"], theme.BUTTON_FONT, anchor="e")

    def draw_buttons(self, app):
        buttons = (
            ("Play again", app.new_game, True),
            ("Leaderboard", app.show_leaderboard, False),
            ("Main menu", app.show_main_menu, False),
        )
        y = 454
        for text, command, primary in buttons:
            button = RoundButton(self.canvas, text, command, primary,
                                 width=340)
            self.canvas.create_window(210, y, window=button)
            y += 50