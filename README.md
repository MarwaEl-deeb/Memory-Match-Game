# 🃏 Memory Match Game

> 🎓 **ITI | AI & Machine Learning Track**
>
> 🐍 **Python Programming Final Project**

Memory Match Game is a two-interface Python memory and matching game built
for the ITI AI & Machine Learning Track final project. A player enters a name,
chooses a difficulty level, and turns over pairs of cards to find every match.

The project includes a Tkinter desktop application and a command-line version.
Both interfaces use the same backend game logic, player validation, scoring
system, and JSON result storage.

## ✨ Features

- Three difficulty levels: Easy, Medium, and Hard
- Randomly shuffled cards and emoji artwork
- Player name validation
- Two-card reveal and mismatch behavior
- Live timer, attempt count, matched-pair count, and score
- Restart and main-menu controls
- Completed-game result screen
- Persistent leaderboard data stored in JSON
- Separate leaderboard rankings for each difficulty level
- A command-line interface for testing and playing

## 🎮 Difficulty Levels

| Level | Grid | Cards | Pairs | Points per matched pair |
|:---|:---:|:---:|:---:|:---:|
| 🟢 Easy | 3 × 4 | 12 | 6 | 100 |
| 🟡 Medium | 4 × 4 | 16 | 8 | 200 |
| 🔴 Hard | 4 × 6 | 24 | 12 | 300 |

The cards are selected from twelve emoji values. A value is used exactly twice
in a game, which guarantees that every board has complete pairs.

## 📜 How to Play

1. 🖥️ Start the desktop app or the command-line app.
2. 👤 Enter a player name.
3. 🎚️ Select Easy, Medium, or Hard.
4. 🃏 Reveal two cards.
5. ✅ If both cards have the same value, they remain revealed.
6. 🔄 If they are different, both cards remain visible briefly and then hide.
7. 🏁 Continue until every pair has been matched.
8. 🏆 The completed result is saved and the results screen is displayed.

Only completed games are added to the leaderboard.

## 👤 Player Name Rules

Names must:

- contain text
- contain at least one letter
- not be blank
- be no longer than 15 characters
- contain only letters, numbers, and spaces

Leading and trailing spaces are removed before the name is used.

## 🎯 Scoring System

Your score starts at 0. Each matched pair adds points based on the selected
difficulty:

- 🟢 Easy: 100 points
- 🟡 Medium: 200 points
- 🔴 Hard: 300 points

The live and final score use this formula:

```text
score = matched pairs x difficulty points
        - mismatch attempts x (difficulty points // 5)
        - floor(elapsed seconds / 30)
```

An attempt is counted when you reveal the second card in a turn. A successful
attempt matches a pair; a mismatch attempt reveals two different values.
Therefore:

```text
mismatch attempts = total attempts - matched pairs
```

The mismatch penalty is one-fifth of the difficulty's pair points, using
integer division: 20 points on Easy, 40 on Medium, and 60 on Hard. The timer
starts when you reveal the first card and stops when the last pair is matched.
Every completed 30-second interval subtracts 1 point; time under the next
30-second interval does not add another penalty. The score updates as pairs
are matched, mismatches occur, and time crosses these intervals. It is floored
at 0 and never becomes negative.

For example, on Easy, matching 2 pairs with 1 mismatch in 65 seconds means
3 total attempts and 2 completed 30-second intervals:

```text
(2 x 100) - (1 x 20) - 2 = 178 points
```

On Medium, a completed game with 8 matched pairs, 2 mismatches, and 2 minutes
of elapsed time (4 completed 30-second intervals) has:

```text
(8 x 200) - (2 x 40) - 4 = 1516 points
```

This system rewards finding pairs, gives more points for each pair on harder
boards, and encourages accurate, timely play by reducing points for mismatches
and elapsed time. The time deduction stays small compared with pair rewards,
and the zero floor prevents penalties from producing a negative score.

## 🃏 Attempt and Match Rules

- A player may reveal at most two cards at a time.
- Selecting an already revealed unmatched card is rejected.
- Selecting an already matched card is rejected.
- The same card position cannot be selected twice in one turn.
- Mismatched cards are hidden after a short delay.
- Matched cards cannot be revealed again or hidden.
- Clicking more cards while mismatched cards are being hidden is blocked.
- Restarting creates a fresh shuffled board and resets the attempt, timer,
  selected-card, and score state.

## 🏅 Leaderboard Ranking

Results are filtered by difficulty and ranked with:

1. Highest score
2. If scores are tied, shortest completion time
3. If time is also tied, fewest attempts

The Tkinter leaderboard displays one difficulty at a time. The command-line
leaderboard does the same and displays the ten best results for the selected
level.

## 🗂️ Project Structure

```text
Memory-Match-Game/
├── README.md
└── src/
    ├── backend/
    │   ├── card.py             # Card value and reveal/match state
    │   ├── game.py             # Board creation and match logic
    │   ├── player.py           # Player name validation
    │   ├── game_result.py      # Completed-game result model
    │   ├── running_game.py     # Timer, attempts, scoring, and game session
    │   ├── game_storage.py     # JSON loading, saving, and leaderboard sorting
    │   ├── test_main.py        # Interactive command-line interface
    │   └── data/
    │       └── results.json    # Saved completed-game results
    └── desktop/
        ├── app.py              # Application entry point
        ├── main_menu.py        # Main menu screen
        ├── set_up.py           # Name and difficulty setup
        ├── game_screen.py      # Tkinter card board
        ├── results_screen.py   # Completed-game summary
        ├── leaderboard.py      # Ranked results screen
        ├── theme.py            # Shared colors and fonts
        └── widgets.py          # Reusable Tkinter widgets
```

## 💾 Data Storage

Completed results are saved to
[`src/backend/data/results.json`](src/backend/data/results.json). Each entry
contains:

```json
{
  "player": "Player name",
  "score": 1518,
  "diff_level": "Medium",
  "attempts": 10,
  "taken_time": 125.4,
  "matched_pairs": 8
}
```

The directory and JSON file are created automatically when the first completed
result is saved.

## 📦 Requirements

No third-party Python package is required. The application uses:

- Python 3.10 or later
- `tkinter` for the desktop interface
- Python standard-library modules such as `json`, `pathlib`, `random`,
  `sys`, and `time`

Tkinter is normally included with Python on Windows. On Debian/Ubuntu Linux,
it may need to be installed separately:

```bash
sudo apt install python3-tk
```

On macOS, use a Python distribution that includes Tkinter, such as the
installer from python.org.

No pip installation is required because the project uses only the Python
standard library.
```

## 🚀 Running the Project

From the project root, run the Tkinter desktop app:

```powershell
python src/desktop/app.py
```

Run the command-line interface:

```powershell
python src/backend/test_main.py
```

The desktop window provides menu, setup, game, leaderboard, and result screens.
Press Escape or use the window-close button to open the exit confirmation.

## 🧪 Testing the Backend Manually

The command-line interface can exercise the full backend logic. It also
includes test commands:

- `p` reveals all cards
- `a` finishes the remaining pairs automatically
- `r` restarts the current game
- `m` returns to the main menu flow
- `q` quits

## 📝 Notes

- Card positions are one-based in the command-line interface.
- Tkinter widget appearance can differ slightly between operating systems.
- Saved scores remain on the local machine in `results.json`.
- The project has no web server or JavaScript dependencies.

<p align="center">
  🃏 <b>Remember the cards. Find the pairs. Beat your best score!</b> 🏆
</p>
