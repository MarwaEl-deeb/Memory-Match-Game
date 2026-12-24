# 🃏 Memory Match Game

> 🎓 **ITI | AI & Machine Learning Track**  
> 🐍 **Python Programming Final Project**

---

## 📌 Project Overview

**Memory Match Game** is an interactive, single-player card-matching game. The player is presented with a board of hidden cards and must find all matching pairs.

The project focuses on creating a clear and enjoyable game experience with multiple difficulty levels, performance statistics, a scoring system, and a leaderboard.

## 💡 The Main Idea

At the beginning of the game, all cards are hidden. The player reveals **two cards at a time** and tries to find matching pairs.

- ✅ If the two cards match, they remain visible.
- 🔄 If they do not match, they are hidden again after a short delay.
- 🏁 The game continues until all pairs have been found.

🎯 **The goal:** Complete the board using as few attempts and as little time as possible while achieving the highest score.

## ✨ Main Features

- 🏠 **Main Menu** — Start a new game, view the leaderboard, or exit.
- 👤 **Player Information** — Enter a player name before starting.
- 🎚️ **Difficulty Levels** — Choose between Easy, Medium, and Hard.
- 🃏 **Card Matching** — Reveal cards and find matching pairs.
- 📊 **Game Statistics** — Track attempts, matched pairs, remaining pairs, elapsed time, and score.
- 🏆 **Scoring System** — Earn a score based on game performance.
- 🎉 **Game Results** — View the final result after completing the game.
- 💾 **Saved Results** — Keep completed game results available after reopening the application.
- 🥇 **Leaderboard** — Compare player results within each difficulty level.
- 🔁 **Game Controls** — Restart, return to the main menu, play again, or exit.

## 🎮 Difficulty Levels

| Level | Board Size | Number of Pairs |
|:---:|:---:|:---:|
| 🟢 Easy | 3 × 4 | 6 |
| 🟡 Medium | 4 × 4 | 8 |
| 🔴 Hard | 4 × 6 | 12 |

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

## 📋 Project Requirements

The detailed requirements are documented in [`PROJECT_REQUIREMENTS.txt`](PROJECT_REQUIREMENTS.txt).

This document is intended to be reviewed, completed, and updated as the project requirements are finalized.

## 🚧 Project Status

**Current Stage:** Planning & Requirements Definition

> 📌 This repository currently contains project documentation only. The application implementation will be added later.

---

<p align="center">
  🃏 <b>Remember the cards. Find the pairs. Beat your best score!</b> 🏆
</p>
