import tkinter as tk
import theme


def round_rect(x1, y1, x2, y2, r):
    """Points of a rounded rectangle, for create_polygon(smooth=True)."""
    return [x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1,
            x2, y1 + r, x2, y1 + r, x2, y2 - r, x2, y2 - r, x2, y2,
            x2 - r, y2, x2 - r, y2, x1 + r, y2, x1 + r, y2, x1, y2,
            x1, y2 - r, x1, y2 - r, x1, y1 + r, x1, y1 + r, x1, y1]


class RoundButton(tk.Canvas):
    """A rounded button usable with the mouse or the keyboard."""

    def __init__(self, parent, text, command, primary=False,
                 width=300, height=48):
        super().__init__(parent, width=width, height=height, bg=theme.PANEL,
                         highlightthickness=0, cursor="hand2", takefocus=True)
        self._command = command
        self._fill = theme.ACCENT if primary else theme.PANEL
        self._hover = theme.ACCENT_HOVER if primary else theme.HEADER
        self._outline = theme.ACCENT if primary else theme.BORDER

        self._shape = self.create_polygon(
            round_rect(2, 2, width - 2, height - 2, 14), smooth=True,
            fill=self._fill, outline=self._outline, width=2)
        self.create_text(width / 2, height / 2, text=text,
                         font=theme.BUTTON_FONT,
                         fill=theme.BACKGROUND if primary else theme.TEXT)

        self.bind("<Enter>", lambda e: self._paint(True))
        self.bind("<Leave>", lambda e: self._paint(False))
        self.bind("<FocusIn>", lambda e: self._paint(True, focused=True))
        self.bind("<FocusOut>", lambda e: self._paint(False))
        for event in ("<ButtonRelease-1>", "<Return>", "<space>"):
            self.bind(event, lambda e: self._command())

    def _paint(self, active, focused=False):
        self.itemconfig(
            self._shape, fill=self._hover if active else self._fill,
            outline=theme.TEXT if focused else self._outline)
