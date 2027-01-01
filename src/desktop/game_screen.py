"""The game board screen (GUI only)."""
import tkinter as tk
import sys
from pathlib import Path
from tkinter import messagebox

sys.path.append(str(Path(__file__).parent / "backend"))

import theme
from widgets import RoundButton, draw_rounded_panel, draw_screen_panel
from game_storage import GameStorage

MISMATCH_DELAY = 1000 
CARD_WIDTH = 64
CARD_HEIGHT = 76
CARD_GAP = 3
BOARD_CENTER_Y = 306

class CardButton(tk.Canvas):
    """One rounded card on the board."""

    def __init__(self, parent, command):
        super().__init__(parent, width=CARD_WIDTH, height=CARD_HEIGHT,
                         bg=theme.PANEL,
                         highlightthickness=0, cursor="hand2")
                         
        self.shape = draw_rounded_panel(
            self, 2, 2, CARD_WIDTH - 2, CARD_HEIGHT - 2, 12, "",
            width=2)
        self.label = self.create_text(
            CARD_WIDTH / 2, CARD_HEIGHT / 2, font=theme.CARD_FONT)
        self.bind("<Button-1>", lambda event: command())
        self.hide()
        self.finish_job = None

    def show(self, value, matched=False):
        outline = theme.ACCENT if matched else theme.CARD_FACE
        self.itemconfig(self.shape, fill=theme.CARD_FACE, outline=outline)
        self.itemconfig(self.label, text=value, fill=theme.BACKGROUND)

    def hide(self):
        self.itemconfig(self.shape, fill=theme.CARD_BACK,
                        outline=theme.CARD_BACK)
        self.itemconfig(self.label, text="?", fill=theme.TEXT)


class GameScreen(tk.Frame):
    def __init__(self, parent, app, session):
        super().__init__(parent, bg=theme.BACKGROUND)
        self.rows, self.columns = session.game.rows, session.game.columns
        self.storage = GameStorage()
        self.app = app
        self.session = session
        self.cards = {}     # (row, column) -> CardButton
        self.timer_job = None              # pending timer update
        self.hide_job = None               # pending mismatch delay
        self.feedback_job = None           # pending backend result dismissal

        self.board_height = self.rows * (CARD_HEIGHT + CARD_GAP * 2)
        board_bottom = BOARD_CENTER_Y + self.board_height / 2
        self.stats_y = max(482, board_bottom + 20)
        self.buttons_y = self.stats_y + 50
        self.canvas_height = max(590, int(self.buttons_y + 54))

        self.canvas = tk.Canvas(self, width=480, height=self.canvas_height,
                                bg=theme.BACKGROUND, highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.draw_panel(session.player.name, session.diff_level)
        self.draw_status()
        self.draw_board()
        self.draw_buttons(app)
        self.timer_job = self.after(200, self.tick)

    def draw_panel(self, name, level):
        draw_screen_panel(self.canvas, 480, self.canvas_height, header_bottom=68)
        self.canvas.create_text(28, 36, text=name, anchor="w",
                                font=theme.HEADER_FONT, fill=theme.TEXT)
        self.canvas.create_text(452, 36, text=level, anchor="e",
                                font=theme.BUTTON_FONT, fill=theme.ACCENT)

    def draw_status(self):
        pairs = self.rows * self.columns // 2
        self.time_text = self.add_stat(128, 95, 200, "Time 00:00")
        self.attempts_text = self.add_stat(352, 95, 200, "Attempts 0")
        self.pairs_text = self.add_stat(88, self.stats_y, 132,
                                        f"Pairs 0/{pairs}")
        self.left_text = self.add_stat(240, self.stats_y, 132,
                                       f"Left {pairs}")
        self.score_text = self.add_stat(392, self.stats_y, 132, "Score 0")
        self.feedback_text = self.canvas.create_text(
            240, 145, text="", width=440, font=("Segoe UI", 11, "bold"),
            fill=theme.CARD_FACE)

    def add_stat(self, x, y, width, text):
        draw_rounded_panel(
            self.canvas, x - width / 2, y - 15, x + width / 2, y + 15,
            12, theme.BUTTON, outline=theme.BORDER)
        return self.canvas.create_text(
            x, y, text=text, anchor="center", font=theme.BUTTON_FONT,
            fill=theme.TEXT)

    def draw_board(self):
        board = tk.Frame(self.canvas, bg=theme.PANEL)
        board_center_y = BOARD_CENTER_Y
        self.canvas.create_window(240, board_center_y, window=board)
        for row in range(self.rows):
            for column in range(self.columns):
                card = CardButton(
                    board,
                    lambda r=row, c=column: self.on_card_click(r, c))
                card.grid(row=row, column=column,
                          padx=CARD_GAP, pady=CARD_GAP)
                self.cards[(row, column)] = card

        board_top = board_center_y - self.board_height / 2
        self.canvas.coords(self.feedback_text, 240, min(145, board_top - 14))

    def draw_buttons(self, app):
        restart = RoundButton(self.canvas, "Restart", self.restart,
                              width=210)
        menu = RoundButton(self.canvas, "Main menu", app.show_main_menu,
                           width=210)
        self.canvas.create_window(128, self.buttons_y, window=restart)
        self.canvas.create_window(352, self.buttons_y, window=menu)

    def on_card_click(self, row, column):
        result = self.session.show_card(row, column)
        self.show_backend_result(result)
        if not isinstance(result, dict):
            return

        self.refresh()
        if result['status'] == 'mismatch':
            self.hide_job = self.after(MISMATCH_DELAY, self.hide_mismatch)
        elif result['status'] == 'game_completed':
            self.finish()

    def show_backend_result(self, result):
        self.clear_backend_result()
        if isinstance(result, dict):
            message = result["status"].replace("_", " ").title()
        else:
            message = str(result)

        self.canvas.itemconfig(self.feedback_text, text=message)
        self.feedback_job = self.after(1500, self.hide_backend_result)

    def hide_backend_result(self):
        self.feedback_job = None
        self.canvas.itemconfig(self.feedback_text, text="")

    def clear_backend_result(self):
        if self.feedback_job is not None:
            self.after_cancel(self.feedback_job)
            self.feedback_job = None
        self.canvas.itemconfig(self.feedback_text, text="")

    def hide_mismatch(self):
        self.hide_job = None
        self.session.hide_mismatch_cards()
        self.refresh()

    def refresh(self):
        for (row, column), button in self.cards.items():
            card = self.session.game.get_card(row, column)
            if card.is_shown:
                button.show(card.value, card.is_matched)
            else:
                button.hide()
        self.update_status()

    def update_status(self):
        game = self.session.game
        minutes, seconds = divmod(int(self.session.taken_time), 60)
        values = (
            (self.time_text, f"Time {minutes:02}:{seconds:02}"),
            (self.attempts_text, f"Attempts {self.session.attempts}"),
            (self.pairs_text, f"Pairs {game.matched_pairs}/{game.pairs_num}"),
            (self.left_text, f"Left {game.remaining_pairs}"),
            (self.score_text, f"Score {self.session.game_score}"),
        )
        for item, text in values:
            self.canvas.itemconfig(item, text=text)

    def tick(self):
        """Update the time and score five times a second."""
        self.update_status()
        self.timer_job = self.after(200, self.tick)

    def finish(self):
        """Save the completed game and open the results screen."""
        result = self.session.final_result
        try:
            self.storage.save_game_results(result)
        except (OSError, RuntimeError) as error:
            messagebox.showerror("Scores", str(error))

        minutes, seconds = divmod(int(result.taken_time), 60)
        summary = {
            "player": result.player,
            "level": result.diff_level,
            "attempts": result.attempts,
            "time": f"{minutes:02}:{seconds:02}",
            "pairs": f"{result.matched_pairs}/{self.session.game.pairs_num}",
            "score": result.score,
        }
        # wait a moment, so the player sees the last pair
        self.finish_job = self.after(
            MISMATCH_DELAY, self.open_results, summary)

    def open_results(self, summary):
        self.finish_job = None
        self.app.show_results(summary)
        
    def cancel_hide(self):
        """Cancel the pending mismatch delay and results screen."""
        if self.hide_job is not None:
            self.after_cancel(self.hide_job)
            self.hide_job = None
        if self.finish_job is not None:
            self.after_cancel(self.finish_job)
            self.finish_job = None

    def restart(self):
        self.cancel_hide()
        self.clear_backend_result()
        self.session.restart()
        self.refresh()

    def destroy(self):
        """Cancel delayed actions before leaving the screen."""
        self.cancel_hide()
        if self.timer_job is not None:
            self.after_cancel(self.timer_job)
            self.timer_job = None
        self.clear_backend_result()
        super().destroy()