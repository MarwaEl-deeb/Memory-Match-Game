# 🃏 Memory Match Game

> 🎓 **ITI | AI & Machine Learning Track**
>
> 🐍 **Python Programming Final Project**

---

## 📌 Project Overview

**Memory Match Game** is an interactive, single-player card-matching game. The player reveals a board of hidden cards and finds every matching pair.

The project focuses on a clear and enjoyable game experience with multiple difficulty levels, performance statistics, a scoring system, and a leaderboard.

---

## 🗂️ Project Structure

```text
Memory-Match-Game/
├── .gitignore
├── AI_Logs.md
├── README.md
├── Requirments.txt        # Python package dependencies
└── src/
    ├── backend/
    │   ├── card.py          # Individual card state
    │   ├── game.py          # Board creation and match logic
    │   ├── game_result.py   # Completed-game result model
    │   ├── game_storage.py  # JSON storage and leaderboard sorting
    │   ├── player.py        # Player name validation
    │   ├── running_game.py  # Session, timer, attempts, and scoring
    │   ├── test_main.py     # Playable command-line interface
    │   └── data/
    │       └── results.json # Saved completed-game results
    └── desktop/
        └── main.py          # Tkinter desktop interface
```

---

## 💡 The Main Idea

At the beginning of the game, all cards are hidden. The player reveals **two cards at a time** and tries to find matching pairs.

- ✅ If the two cards match, they remain visible.
- 🔄 If they do not match, they are hidden again after a short delay.
- 🏁 The game continues until all pairs have been found.

🎯 **The goal:** Complete the board using as few attempts and as little time as possible while achieving the highest score.

---

## ✨ Main Features

- 🏠 **Main Menu** — Start a new game, view the leaderboard, or exit.
- 👤 **Player Information** — Enter a player name before starting.
- 🎚️ **Difficulty Levels** — Choose Easy, Medium, or Hard.
- 🃏 **Command-Line Gameplay** — Reveal cards and find matching pairs.
- ⏱️ **Live Statistics** — Track time, attempts, matched pairs, remaining pairs, and score.
- 📊 **Results and Leaderboard** — Save completed games and rank results by difficulty.
- 🖥️ **Tkinter Interface** — Native menu, setup, game, leaderboard, and results screens.

---

## 🎮 Difficulty Levels

| Level | Board Size | Number of Pairs |
|:---:|:---:|:---:|
| 🟢 Easy | 3 × 4 | 6 |
| 🟡 Medium | 4 × 4 | 8 |
| 🔴 Hard | 4 × 6 | 12 |

## 📦 Install Dependencies

The Python desktop app uses only Python standard-library modules, and the web
server uses Node.js built-ins. There are no third-party packages to download
currently. From the project root, run:

```powershell
python -m pip install -r Requirments.txt
```

Tkinter is included with standard Windows Python installations. On Linux, if
Tkinter is missing, install it through the system package manager (for example,
`sudo apt install python3-tk` on Debian/Ubuntu); it is not installed with pip.
Node.js is required to run the web interface, but no `npm install` is needed.

## 📜 Main Game Rules

1. All cards are hidden when a new game starts.
2. The player can reveal no more than two unmatched cards at a time.
3. The same card cannot be selected twice in one attempt.
4. Previously matched cards cannot be selected again.
5. Matching cards remain visible.
6. Non-matching cards are hidden again after a short delay.
7. One attempt is counted after two valid cards have been selected.
8. The timer starts when the player clicks the first card.
9. The game ends when all pairs have been matched.
10. Only completed games are recorded in the leaderboard.

## 🎯 Project Goals

- 🧠 Create an enjoyable game that challenges the player's memory.
- ⚖️ Provide different difficulty levels for different skill levels.
- ⏱️ Track player performance using time, attempts, and score.
- 🏅 Allow players to compare their results through a leaderboard.

## 🪟 Run the Desktop Version

The Tkinter desktop interface uses Python's standard library and requires no
additional packages:

```powershell
python src/desktop/main.py
```

It includes the home, setup, game, leaderboard, and results screens and uses
the website's colors and layout. Native Tkinter widgets may render slightly
differently from the browser. Gameplay itself remains a placeholder.

## 📋 Dependency File

The pip-compatible dependency list is in
[`Requirments.txt`](Requirments.txt). No third-party Python packages are
currently required.

## 🚧 Project Status

**Current Stage:** Web screens and Tkinter desktop interface; gameplay is pending

> 📌 Both interfaces provide the menu, setup, game screen, leaderboard, and
> results UI. Card matching, scoring, and completed-game persistence are not
> implemented yet.

---

<p align="center">
  🃏 <b>Remember the cards. Find the pairs. Beat your best score!</b> 🏆
</p>
