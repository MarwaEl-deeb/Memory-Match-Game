import tkinter as tk
from typing import Any, Dict, Optional


DIFFICULTIES = {
    "easy": {"name": "Easy", "board": "3 × 4", "pairs": 6},
    "medium": {"name": "Medium", "board": "4 × 4", "pairs": 8},
    "hard": {"name": "Hard", "board": "4 × 6", "pairs": 12},
}

PALETTES = {
    "light": {
        "page": "#f6f9f8",
        "page_accent": "#edf6f3",
        "surface": "#ffffff",
        "surface_soft": "#f8fbfa",
        "ink": "#18322f",
        "ink_strong": "#102723",
        "muted": "#758783",
        "line": "#e8efec",
        "teal": "#138f80",
        "teal_strong": "#087b6d",
        "teal_soft": "#e5f5f1",
    },
    "dark": {
        "page": "#121b1a",
        "page_accent": "#1b2a26",
        "surface": "#1d2b27",
        "surface_soft": "#202f2c",
        "ink": "#d5e3de",
        "ink_strong": "#eff7f3",
        "muted": "#9aaca5",
        "line": "#30413c",
        "teal": "#53c2a8",
        "teal_strong": "#65cfb5",
        "teal_soft": "#203c35",
    },
}


def rounded_rectangle_points(width: int, height: int, radius: int) -> list:
    left = 1
    top = 1
    right = max(left + 1, width - 1)
    bottom = max(top + 1, height - 1)
    corner = max(2, min(radius, (right - left) // 2, (bottom - top) // 2))
    return [
        left + corner, top,
        right - corner, top,
        right, top,
        right, top + corner,
        right, bottom - corner,
        right, bottom,
        right - corner, bottom,
        left + corner, bottom,
        left, bottom,
        left, bottom - corner,
        left, top + corner,
        left, top,
    ]


class RoundedPanel(tk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
        parent_background: str,
        fill: str,
        outline: str,
        radius: int,
        content_padx: int,
        content_pady: int,
        width: Optional[int] = None,
        height: Optional[int] = None,
    ) -> None:
        super().__init__(
            parent,
            bg=parent_background,
            bd=0,
            highlightthickness=0,
            width=width,
            height=height,
        )
        self.fill = fill
        self.outline = outline
        self.radius = radius
        self.canvas = tk.Canvas(
            self,
            bg=parent_background,
            bd=0,
            highlightthickness=0,
        )
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.content = tk.Frame(self, bg=fill, bd=0)
        inset = max(5, min(11, radius // 2))
        self.content.pack(
            fill="both",
            expand=True,
            padx=inset + max(0, content_padx - inset),
            pady=inset + max(0, content_pady - inset),
        )
        self.canvas.bind("<Configure>", self._redraw)

    def _redraw(self, event: tk.Event) -> None:
        self.canvas.delete("panel")
        self.canvas.create_polygon(
            rounded_rectangle_points(event.width, event.height, self.radius),
            smooth=True,
            splinesteps=20,
            fill=self.fill,
            outline=self.outline,
            width=1,
            tags="panel",
        )


class RoundedButton(tk.Canvas):
    def __init__(
        self,
        parent: tk.Widget,
        text: str,
        command: Any,
        parent_background: str,
        fill: str,
        foreground: str,
        hover_fill: str,
        outline: str,
        focus_color: str,
        font: tuple,
        compact: bool,
        centered: bool,
        radius: int,
        width: Optional[int] = None,
        height: Optional[int] = None,
    ) -> None:
        super().__init__(
            parent,
            bg=parent_background,
            bd=0,
            highlightthickness=0,
            takefocus=True,
            cursor="hand2",
            width=width or 190,
            height=height or (42 if compact else 54),
        )
        self.text = text
        self.command = command
        self.fill = fill
        self.foreground = foreground
        self.hover_fill = hover_fill
        self.outline = outline
        self.focus_color = focus_color
        self.font = font
        self.centered = centered
        self.radius = radius
        self.is_hovered = False
        self.is_pressed = False

        self.bind("<Configure>", self._redraw)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        self.bind("<Return>", self._on_key)
        self.bind("<space>", self._on_key)
        self.bind("<FocusIn>", self._redraw)
        self.bind("<FocusOut>", self._redraw)

    def _redraw(self, event: Optional[tk.Event] = None) -> None:
        if (
            event is not None
            and isinstance(event.width, int)
            and isinstance(event.height, int)
        ):
            width = event.width
            height = event.height
        else:
            width = self.winfo_width()
            height = self.winfo_height()
        if width < 4 or height < 4:
            return

        self.delete("button")
        fill = self.hover_fill if self.is_hovered or self.is_pressed else self.fill
        has_focus = self.focus_get() is self
        self.create_polygon(
            rounded_rectangle_points(width, height, self.radius),
            smooth=True,
            splinesteps=18,
            fill=fill,
            outline=self.focus_color if has_focus else self.outline,
            width=2 if has_focus else 1,
            tags="button",
        )
        padding = 15 if not self.centered else 7
        self.create_text(
            width / 2 if self.centered else padding,
            height / 2,
            text=self.text,
            fill=self.foreground,
            font=self.font,
            anchor="center" if self.centered else "w",
            justify="center" if self.centered else "left",
            width=max(1, width - padding * 2),
            tags="button",
        )

    def _on_enter(self, _event: tk.Event) -> None:
        if _event.widget is self:
            self.is_hovered = True
            self._redraw()

    def _on_leave(self, _event: tk.Event) -> None:
        if _event.widget is self:
            self.is_hovered = False
            self.is_pressed = False
            self._redraw()

    def _on_press(self, _event: tk.Event) -> None:
        if _event.widget is self:
            self.focus_set()
            self.is_pressed = True
            self._redraw()

    def _on_release(self, event: tk.Event) -> None:
        was_pressed = self.is_pressed
        self.is_pressed = False
        self._redraw()
        if was_pressed and 0 <= event.x <= self.winfo_width() and 0 <= event.y <= self.winfo_height():
            self.command()

    def _on_key(self, _event: tk.Event) -> str:
        if _event.widget is self:
            self.command()
        return "break"


class MemoryMatchDesktop(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Memory Match Game")
        self.geometry("1180x820")
        self.minsize(920, 700)

        self.theme_name = "light"
        self.page_name = "home"
        self.player_name = tk.StringVar(self)
        self.difficulty = tk.StringVar(self, value="easy")
        self.leaderboard_difficulty = "easy"
        self.setup_error = ""
        self.last_result: Optional[Dict[str, Any]] = None

        self._render()

    def color(self, name: str) -> str:
        return PALETTES[self.theme_name][name]

    def _render(self) -> None:
        for child in self.winfo_children():
            child.destroy()

        self.configure(background=self.color("page"))
        shell = tk.Frame(self, background=self.color("page"))
        shell.pack(fill="both", expand=True)

        self._build_header(shell)
        self.content = tk.Frame(shell, background=self.color("page"))
        self.content.pack(fill="both", expand=True, padx=44, pady=(18, 20))
        self._build_footer(shell)

        screens = {
            "home": self._show_home,
            "setup": self._show_setup,
            "game": self._show_game,
            "leaderboard": self._show_leaderboard,
            "results": self._show_results,
        }
        screens[self.page_name]()

    def _build_header(self, parent: tk.Widget) -> None:
        header = tk.Frame(parent, background=self.color("page"))
        header.pack(fill="x", padx=44, pady=(24, 8))

        brand = tk.Frame(header, background=self.color("page"))
        brand.pack(side="left")
        mark = tk.Canvas(
            brand,
            width=42,
            height=42,
            background=self.color("teal_soft"),
            highlightthickness=0,
        )
        mark.pack(side="left", padx=(0, 11))
        mark.create_rectangle(10, 8, 27, 33, outline=self.color("teal"), width=2)
        mark.create_rectangle(16, 7, 33, 32, fill=self.color("surface"), outline=self.color("teal"), width=2)
        mark.create_text(24, 19, text="+", fill=self.color("teal"), font=("Segoe UI", 14, "bold"))
        self._label(brand, "memory", font=("Segoe UI", 14, "bold"), foreground=self.color("ink_strong")).pack(
            side="left"
        )
        self._label(brand, "match", font=("Segoe UI", 14, "bold"), foreground=self.color("teal")).pack(
            side="left"
        )

        actions = tk.Frame(header, background=self.color("page"))
        actions.pack(side="right")
        if self.page_name != "home":
            self._button(
                actions,
                "‹  Main menu",
                self.show_home,
                primary=False,
                compact=True,
            ).pack(side="left", padx=(0, 10))
        self._button(
            actions,
            "☀" if self.theme_name == "dark" else "☾",
            self._toggle_theme,
            primary=False,
            compact=True,
            width=3,
        ).pack(side="left")

    def _build_footer(self, parent: tk.Widget) -> None:
        footer = tk.Frame(parent, background=self.color("page"))
        footer.pack(fill="x", padx=44, pady=(0, 16))
        self._label(
            footer,
            "Made with care  ♥  for the ITI · AI & Machine Learning Track",
            font=("Segoe UI", 9),
            foreground=self.color("muted"),
        ).pack(side="left")
        self._label(
            footer,
            "Python Programming Final Project",
            font=("Segoe UI", 9),
            foreground=self.color("muted"),
        ).pack(side="right")

    def _label(
        self,
        parent: tk.Widget,
        text: str,
        font: tuple = ("Segoe UI", 11),
        foreground: Optional[str] = None,
        background: Optional[str] = None,
        **options: Any,
    ) -> tk.Label:
        return tk.Label(
            parent,
            text=text,
            font=font,
            fg=foreground or self.color("ink"),
            bg=background or self.color("page"),
            **options,
        )

    def _panel(
        self,
        parent: tk.Widget,
        padx: int = 14,
        pady: int = 12,
        radius: int = 18,
        fill: Optional[str] = None,
        outline: Optional[str] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
    ) -> RoundedPanel:
        return RoundedPanel(
            parent,
            parent_background=parent.cget("bg"),
            fill=fill or self.color("surface"),
            outline=outline or self.color("line"),
            radius=radius,
            content_padx=padx,
            content_pady=pady,
            width=width,
            height=height,
        )

    def _button(
        self,
        parent: tk.Widget,
        text: str,
        command: Any,
        primary: bool,
        compact: bool = False,
        width: Optional[int] = None,
    ) -> RoundedButton:
        background = self.color("teal") if primary else self.color("surface")
        foreground = "#ffffff" if primary else self.color("ink")
        button_width = (44 if width is not None else max(108, len(text) * 8 + 24)) if compact else None
        return RoundedButton(
            parent,
            text,
            command,
            parent_background=parent.cget("bg"),
            fill=background,
            foreground=foreground,
            hover_fill=self.color("teal_strong") if primary else self.color("surface_soft"),
            outline=self.color("teal") if primary else self.color("line"),
            focus_color=self.color("teal_strong"),
            font=("Segoe UI", 10 if compact else 11, "bold"),
            compact=compact,
            centered=compact,
            radius=16 if compact else 14,
            width=button_width,
            height=42 if compact else 54,
        )

    def _eyebrow(self, parent: tk.Widget, text: str) -> None:
        self._label(
            parent,
            f"—  {text.upper()}",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("teal_strong"),
        ).pack(anchor="w", pady=(0, 12))

    def _hero_title(self, parent: tk.Widget, first: str, second: str) -> None:
        self._label(
            parent,
            first,
            font=("Segoe UI", 34, "bold"),
            foreground=self.color("ink_strong"),
        ).pack(anchor="w")
        self._label(
            parent,
            second,
            font=("Segoe UI", 34, "bold"),
            foreground=self.color("teal"),
        ).pack(anchor="w", pady=(0, 10))

    def _toggle_theme(self) -> None:
        self.theme_name = "dark" if self.theme_name == "light" else "light"
        self._render()

    def show_home(self) -> None:
        self.page_name = "home"
        self._render()

    def show_setup(self) -> None:
        self.setup_error = ""
        self.page_name = "setup"
        self._render()

    def show_game(self) -> None:
        self.page_name = "game"
        self._render()

    def show_leaderboard(self) -> None:
        self.page_name = "leaderboard"
        self._render()

    def show_results(self, result: Optional[Dict[str, Any]] = None) -> None:
        self.last_result = result
        self.page_name = "results"
        self._render()

    def _show_home(self) -> None:
        layout = tk.Frame(self.content, bg=self.color("page"))
        layout.pack(fill="both", expand=True)
        layout.grid_columnconfigure(0, weight=11, uniform="home")
        layout.grid_columnconfigure(1, weight=9, uniform="home")
        layout.grid_rowconfigure(0, weight=1)

        copy = tk.Frame(layout, bg=self.color("page"))
        copy.grid(row=0, column=0, sticky="nsew", padx=(0, 40))
        self._eyebrow(copy, "Memory · Focus · Fun")
        self._hero_title(copy, "A little play.", "A sharper mind.")
        self._label(
            copy,
            "Welcome to Memory Match Game — your cheerful challenge to flip, focus, and find every matching pair.",
            font=("Segoe UI", 12),
            foreground=self.color("muted"),
            justify="left",
            wraplength=430,
        ).pack(anchor="w", pady=(0, 22))

        menu_panel = self._panel(copy, padx=20, pady=18)
        menu_panel.pack(fill="x", anchor="w")
        menu = menu_panel.content
        self._label(
            menu,
            "READY WHEN YOU ARE",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w", pady=(0, 10))
        self._button(menu, "▶   Start New Game   →", self.show_setup, primary=True).pack(fill="x", pady=5)
        self._button(menu, "♜   View Leaderboard   →", self.show_leaderboard, primary=False).pack(fill="x", pady=5)
        self._button(menu, "↪   Exit Game", self.destroy, primary=False).pack(fill="x", pady=(5, 0))

        self._label(
            copy,
            "ⓘ   Take your time. Every great streak starts with one good match.",
            font=("Segoe UI", 10),
            foreground=self.color("muted"),
            wraplength=430,
            justify="left",
        ).pack(anchor="w", pady=(17, 0))

        self._build_art_panel(layout, setup=False)

    def _build_art_panel(self, parent: tk.Widget, setup: bool) -> None:
        art_panel = self._panel(
            parent,
            padx=25,
            pady=23,
            fill=self.color("page_accent"),
            width=420,
            height=450 if not setup else 390,
        )
        art_panel.grid(row=0, column=1, sticky="nsew")
        art_panel.grid_propagate(False)
        art = art_panel.content

        title = "A FRESH START" if setup else "YOUR MOMENT OF FOCUS"
        self._label(
            art,
            title,
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("teal_strong"),
            background=self.color("page_accent"),
        ).pack(anchor="w", pady=(0, 5))

        cards = tk.Frame(art, bg=self.color("page_accent"))
        cards.pack(expand=True)
        card_colors = ["#dff1e9", "#f8e5e0", "#eae5f5", "#e6f3ec"]
        symbols = ["✿", "♡", "☾", "✳"]
        for index, (symbol, card_color) in enumerate(zip(symbols, card_colors)):
            card_fill = card_color if self.theme_name == "light" else self.color("surface")
            card_panel = self._panel(
                cards,
                padx=0,
                pady=0,
                radius=16,
                fill=card_fill,
                width=110,
                height=86,
            )
            card_panel.grid(row=index // 2, column=index % 2, padx=9, pady=9)
            card_panel.grid_propagate(False)
            self._label(
                card_panel.content,
                symbol,
                font=("Segoe UI Symbol", 30, "bold"),
                foreground=self.color("teal_strong") if index != 1 else "#cc7774",
                background=card_fill,
            ).pack(expand=True, fill="both")

        caption_panel = self._panel(art, padx=15, pady=12)
        caption_panel.pack(fill="x", pady=(0, 5))
        caption = caption_panel.content
        self._label(
            caption,
            "✦   Ready, set, remember.",
            font=("Segoe UI", 11, "bold"),
            background=self.color("surface"),
        ).pack(anchor="w")
        self._label(
            caption,
            "One pair at a time.",
            font=("Segoe UI", 9),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w", padx=(23, 0), pady=(3, 0))

    def _show_setup(self) -> None:
        layout = tk.Frame(self.content, bg=self.color("page"))
        layout.pack(fill="both", expand=True)
        layout.grid_columnconfigure(0, weight=11, uniform="setup")
        layout.grid_columnconfigure(1, weight=9, uniform="setup")
        layout.grid_rowconfigure(0, weight=1)

        form_side = tk.Frame(layout, bg=self.color("page"))
        form_side.grid(row=0, column=0, sticky="nsew", padx=(0, 38))
        self._eyebrow(form_side, "Your game, your pace")
        self._hero_title(form_side, "Make your", "first move.")
        self._label(
            form_side,
            "Choose a name and a challenge level. Your next little brain break starts right here.",
            font=("Segoe UI", 11),
            foreground=self.color("muted"),
            wraplength=440,
            justify="left",
        ).pack(anchor="w", pady=(0, 17))

        form_panel = self._panel(form_side, padx=18, pady=17)
        form_panel.pack(fill="x")
        form = form_panel.content
        self._label(
            form,
            "PLAYER NAME",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w", pady=(0, 7))
        entry_panel = self._panel(
            form,
            padx=6,
            pady=5,
            radius=14,
            fill=self.color("surface_soft"),
            outline=self.color("line"),
        )
        entry_panel.pack(fill="x", pady=(0, 12))
        entry = tk.Entry(
            entry_panel.content,
            textvariable=self.player_name,
            font=("Segoe UI", 11),
            fg=self.color("ink"),
            bg=self.color("surface_soft"),
            insertbackground=self.color("teal"),
            relief="flat",
            highlightthickness=0,
        )
        entry.pack(fill="x", ipady=6)

        self._label(
            form,
            "CHOOSE YOUR DIFFICULTY",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w")
        self._label(
            form,
            "Pick the board that feels right for you.",
            font=("Segoe UI", 9),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w", pady=(3, 9))

        choices = tk.Frame(form, bg=self.color("surface"))
        choices.pack(fill="x")
        for column, (key, detail) in enumerate(DIFFICULTIES.items()):
            choices.grid_columnconfigure(column, weight=1, uniform="difficulty")
            selected = key == self.difficulty.get()
            option = RoundedButton(
                choices,
                text=f"{detail['name']}\n{detail['board']}\n{detail['pairs']} pairs",
                command=lambda value=key: self._select_difficulty(value),
                parent_background=self.color("surface"),
                fill=self.color("teal_soft") if selected else self.color("surface_soft"),
                foreground=self.color("ink"),
                hover_fill=self.color("teal_soft"),
                outline=self.color("teal") if selected else self.color("line"),
                focus_color=self.color("teal_strong"),
                font=("Segoe UI", 9, "bold"),
                compact=True,
                centered=True,
                radius=15,
                width=125,
                height=91,
            )
            option.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 5, 5))

        selected_detail = DIFFICULTIES[self.difficulty.get()]
        summary_panel = self._panel(form, padx=12, pady=10)
        summary_panel.pack(fill="x", pady=(12, 10))
        summary = summary_panel.content
        self._label(
            summary,
            f"✦  YOUR CHALLENGE    {selected_detail['name']} · {selected_detail['board']} board · {selected_detail['pairs']} pairs",
            font=("Segoe UI", 9, "bold"),
            background=self.color("surface"),
            wraplength=400,
            justify="left",
        ).pack(anchor="w")

        if self.setup_error:
            self._label(
                form,
                self.setup_error,
                font=("Segoe UI", 9),
                foreground="#c45d58",
                background=self.color("surface"),
            ).pack(anchor="w", pady=(0, 7))
        self._button(form, "▶   Start Game   →", self._start_game, primary=True).pack(fill="x")
        self._build_art_panel(layout, setup=True)

    def _select_difficulty(self, key: str) -> None:
        self.difficulty.set(key)
        self._render()

    def _start_game(self) -> None:
        if not self.player_name.get().strip():
            self.setup_error = "Please enter your name before starting."
            self._render()
            return
        self.player_name.set(self.player_name.get().strip())
        self.setup_error = ""
        self.show_game()

    def _show_game(self) -> None:
        difficulty = DIFFICULTIES[self.difficulty.get()]
        heading = tk.Frame(self.content, bg=self.color("page"))
        heading.pack(fill="x", pady=(0, 18))
        intro = tk.Frame(heading, bg=self.color("page"))
        intro.pack(side="left", fill="x", expand=True)
        self._eyebrow(intro, "Your matching moment")
        self._hero_title(intro, "Find every pair.", self.player_name.get().strip() or "Player")
        self._label(
            intro,
            f"{difficulty['name']} challenge · {difficulty['pairs']} pairs to find",
            font=("Segoe UI", 11),
            foreground=self.color("muted"),
        ).pack(anchor="w")

        controls = tk.Frame(heading, bg=self.color("page"))
        controls.pack(side="right", anchor="s", pady=(24, 0))
        self._button(controls, "↻  Restart", self._restart_preview, primary=False, compact=True).pack(
            side="left", padx=(0, 8)
        )
        self._button(controls, "⌂  Main Menu", self.show_home, primary=False, compact=True).pack(side="left")

        stats = tk.Frame(self.content, bg=self.color("page"))
        stats.pack(fill="x", pady=(0, 17))
        for column in range(4):
            stats.grid_columnconfigure(column, weight=1, uniform="stats")
        values = (
            ("◷", "TIME", "00:00"),
            ("↻", "ATTEMPTS", "0"),
            ("♡", "PAIRS", f"0 / {difficulty['pairs']}"),
            ("✦", "SCORE", "0"),
        )
        for column, (icon, label, value) in enumerate(values):
            self._build_stat(stats, column, icon, label, value)

        self.game_status = self._label(
            self.content,
            "Gameplay will start here when the Python game is connected.",
            font=("Segoe UI", 10),
            foreground=self.color("muted"),
        )
        self.game_status.pack(pady=(0, 12))
        board_panel = self._panel(
            self.content,
            padx=20,
            pady=18,
            radius=22,
            height=260,
        )
        board_panel.pack(fill="both", expand=True)
        board_panel.pack_propagate(False)
        board = board_panel.content
        self._label(
            board,
            "MEMORY GAME",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("teal_strong"),
            background=self.color("surface"),
        ).pack(expand=True, pady=(65, 0))
        self._label(
            board,
            "The Python game board will appear here.",
            font=("Segoe UI", 11),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(expand=True, pady=(0, 65))

    def _build_stat(self, parent: tk.Widget, column: int, icon: str, label: str, value: str) -> None:
        card_panel = self._panel(parent, padx=12, pady=11)
        card_panel.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 8, 0))
        card = card_panel.content
        self._label(
            card,
            f"{icon}   {label}",
            font=("Segoe UI", 8, "bold"),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w")
        self._label(
            card,
            value,
            font=("Segoe UI", 17, "bold"),
            foreground=self.color("ink_strong"),
            background=self.color("surface"),
        ).pack(anchor="w", pady=(4, 0))

    def _restart_preview(self) -> None:
        self.game_status.configure(text="The round is ready to restart when Python gameplay is connected.")

    def _show_leaderboard(self) -> None:
        self._eyebrow(self.content, "The hall of fame")
        self._hero_title(self.content, "Every match.", "A place on the board.")
        self._label(
            self.content,
            "See how players stack up. Each difficulty has its own leaderboard, so every win gets its moment.",
            font=("Segoe UI", 11),
            foreground=self.color("muted"),
            wraplength=660,
            justify="left",
        ).pack(anchor="w", pady=(0, 18))

        card_panel = self._panel(self.content, padx=22, pady=20, radius=22)
        card_panel.pack(fill="both", expand=True)
        card = card_panel.content
        card_header = tk.Frame(card, bg=self.color("surface"))
        card_header.pack(fill="x")
        left = tk.Frame(card_header, bg=self.color("surface"))
        left.pack(side="left")
        self._label(left, "PLAYER RANKINGS", font=("Segoe UI", 8, "bold"), foreground=self.color("muted"),
                    background=self.color("surface")).pack(anchor="w")
        self._label(left, "Leaderboard", font=("Segoe UI", 18, "bold"), foreground=self.color("ink_strong"),
                    background=self.color("surface")).pack(anchor="w", pady=(3, 0))
        history_panel = self._panel(
            card_header,
            padx=10,
            pady=6,
            radius=13,
            fill=self.color("teal_soft"),
            outline=self.color("teal_soft"),
        )
        history_panel.pack(side="right")
        self._label(
            history_panel.content,
            "History coming soon",
            font=("Segoe UI", 9, "bold"),
            foreground=self.color("teal_strong"),
            background=self.color("teal_soft"),
        ).pack()

        filters = tk.Frame(card, bg=self.color("surface"))
        filters.pack(fill="x", pady=(18, 12))
        for column, (key, detail) in enumerate(DIFFICULTIES.items()):
            selected = self.leaderboard_difficulty == key
            self._button(
                filters,
                f"{detail['name']}   {detail['pairs']} pairs",
                lambda value=key: self._select_leaderboard_difficulty(value),
                primary=selected,
                compact=True,
            ).grid(row=0, column=column, sticky="ew", padx=(0, 8))
            filters.grid_columnconfigure(column, weight=1)

        table = tk.Frame(card, bg=self.color("surface"))
        table.pack(fill="both", expand=True, pady=(4, 0))
        table.grid_columnconfigure(1, weight=1)
        headings = ("Rank", "Player", "Attempts", "Time", "Score")
        widths = (12, 38, 16, 16, 16)
        for column, (heading, width) in enumerate(zip(headings, widths)):
            self._label(
                table,
                heading,
                font=("Segoe UI", 9, "bold"),
                foreground=self.color("muted"),
                background=self.color("surface_soft"),
                width=width,
                anchor="w" if column == 1 else "center",
                padx=8,
                pady=11,
            ).grid(row=0, column=column, sticky="ew")

        level = DIFFICULTIES[self.leaderboard_difficulty]["name"]
        empty_panel = self._panel(
            table,
            padx=20,
            pady=20,
            radius=18,
            fill=self.color("surface_soft"),
            outline=self.color("surface_soft"),
        )
        empty_panel.grid(row=1, column=0, columnspan=5, sticky="nsew", pady=(8, 0))
        empty = empty_panel.content
        self._label(
            empty,
            f"No {level} scores yet",
            font=("Segoe UI", 13, "bold"),
            foreground=self.color("ink_strong"),
            background=self.color("surface_soft"),
        ).pack(pady=(0, 5))
        self._label(
            empty,
            "Scores and rankings will appear here when leaderboard history is added.",
            font=("Segoe UI", 10),
            foreground=self.color("muted"),
            background=self.color("surface_soft"),
        ).pack()

    def _select_leaderboard_difficulty(self, key: str) -> None:
        self.leaderboard_difficulty = key
        self.page_name = "leaderboard"
        self._render()

    def _show_results(self) -> None:
        self._eyebrow(self.content, "A moment to celebrate")
        self._label(
            self.content,
            "Congratulations!",
            font=("Segoe UI", 34, "bold"),
            foreground=self.color("ink_strong"),
        ).pack(anchor="center", pady=(0, 5))
        self._label(
            self.content,
            "Here is your final score and game breakdown.",
            font=("Segoe UI", 11),
            foreground=self.color("muted"),
        ).pack(anchor="center", pady=(0, 20))

        summary = self.last_result or {}
        card_panel = self._panel(self.content, padx=18, pady=18, radius=22)
        card_panel.pack(fill="both", expand=True)
        card = card_panel.content
        card.grid_columnconfigure(0, weight=4)
        card.grid_columnconfigure(1, weight=7)
        score_panel = self._panel(
            card,
            padx=20,
            pady=25,
            radius=18,
            fill=self.color("teal_strong"),
            outline=self.color("teal_strong"),
        )
        score_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 9))
        score_content = score_panel.content
        self._label(score_content, "★", font=("Segoe UI Symbol", 28, "bold"), foreground="#ffdf9f",
                    background=self.color("teal_strong")).pack(pady=(28, 8))
        self._label(score_content, "FINAL SCORE", font=("Segoe UI", 9, "bold"), foreground="#d9f2eb",
                    background=self.color("teal_strong")).pack()
        self._label(score_content, str(summary.get("score", "—")), font=("Segoe UI", 36, "bold"),
                    foreground="#ffffff", background=self.color("teal_strong")).pack(pady=5)
        self._label(score_content, "WELL DONE!", font=("Segoe UI", 9, "bold"), foreground="#d9f2eb",
                    background=self.color("teal_strong")).pack()

        details_panel = self._panel(card, padx=22, pady=20, radius=18)
        details_panel.grid(row=0, column=1, sticky="nsew")
        details = details_panel.content
        self._label(
            details,
            "Finish a game to see your score and stats here." if not summary else "Your completed game summary is ready.",
            font=("Segoe UI", 10),
            foreground=self.color("muted"),
            background=self.color("surface"),
        ).pack(anchor="w", pady=(0, 12))

        difficulty_key = summary.get("difficulty", self.difficulty.get())
        difficulty = DIFFICULTIES.get(difficulty_key, DIFFICULTIES["easy"])
        values = (
            ("PLAYER", summary.get("playerName", "—")),
            ("DIFFICULTY", f"{difficulty['name']} · {difficulty['board']}" if summary else "—"),
            ("ATTEMPTS", summary.get("attempts", "—")),
            ("TIME", self._format_time(summary.get("timeSeconds"))),
            ("PAIRS MATCHED", f"{summary.get('pairsFound', '—')} / {summary.get('totalPairs', '—')}"),
        )
        grid = tk.Frame(details, bg=self.color("surface"))
        grid.pack(fill="x")
        for index, (label, value) in enumerate(values):
            row, column = divmod(index, 2)
            stat = self._panel(grid, padx=11, pady=9)
            stat.grid(row=row, column=column, sticky="nsew", padx=(0, 7), pady=(0, 7))
            grid.grid_columnconfigure(column, weight=1)
            self._label(stat, label, font=("Segoe UI", 8, "bold"), foreground=self.color("muted"),
                        background=self.color("surface")).pack(anchor="w")
            self._label(stat, str(value), font=("Segoe UI", 11, "bold"), foreground=self.color("ink_strong"),
                        background=self.color("surface")).pack(anchor="w", pady=(3, 0))
        self._button(details, "▶   Play Again   →", self.show_setup, primary=True).pack(fill="x", pady=(8, 0))

    @staticmethod
    def _format_time(seconds: Any) -> str:
        if not isinstance(seconds, (int, float)):
            return "—"
        total = max(0, int(seconds))
        minutes, remaining = divmod(total, 60)
        return f"{minutes:02d}:{remaining:02d}"


def main() -> None:
    app = MemoryMatchDesktop()
    app.mainloop()


if __name__ == "__main__":
    main()
