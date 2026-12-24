const themeToggle = document.querySelector("[data-theme-toggle]");
const toast = document.querySelector("[data-toast]");
const themeColor = document.querySelector('meta[name="theme-color"]');
const savedTheme = localStorage.getItem("memory-match-theme");
const DIFFICULTIES = {
  easy: { name: "Easy", board: "3 × 4", pairs: "6 pairs", pairCount: 6 },
  medium: { name: "Medium", board: "4 × 4", pairs: "8 pairs", pairCount: 8 },
  hard: { name: "Hard", board: "4 × 6", pairs: "12 pairs", pairCount: 12 },
};

let toastTimeout;

function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  const isDark = theme === "dark";
  themeToggle.setAttribute("aria-pressed", String(isDark));
  themeToggle.setAttribute("aria-label", `Switch to ${isDark ? "light" : "dark"} theme`);
  themeColor.setAttribute("content", isDark ? "#121b1a" : "#f6f9f8");
  localStorage.setItem("memory-match-theme", theme);
}

function showToast(message) {
  window.clearTimeout(toastTimeout);
  toast.textContent = message;
  toast.hidden = false;
  toastTimeout = window.setTimeout(() => {
    toast.hidden = true;
  }, 3800);
}

function isValidResult(result) {
  return result !== null
    && typeof result === "object"
    && !Array.isArray(result)
    && typeof result.playerName === "string"
    && result.playerName.trim().length > 0
    && Object.prototype.hasOwnProperty.call(DIFFICULTIES, result.difficulty)
    && Number.isInteger(result.attempts)
    && result.attempts > 0
    && Number.isFinite(result.timeSeconds)
    && result.timeSeconds >= 0
    && Number.isFinite(result.score)
    && result.score >= 0;
}

function isValidGameResult(result) {
  return isValidResult(result)
    && Number.isInteger(result.pairsFound)
    && Number.isInteger(result.totalPairs)
    && result.pairsFound === result.totalPairs
    && result.totalPairs === DIFFICULTIES[result.difficulty].pairCount;
}

function formatTime(timeSeconds) {
  const totalSeconds = Math.floor(timeSeconds);
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}

setTheme(savedTheme === "dark" ? "dark" : "light");

themeToggle.addEventListener("click", () => {
  const nextTheme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  setTheme(nextTheme);
});

const leaderboard = document.querySelector("[data-leaderboard]");
if (leaderboard) {
  const rows = leaderboard.querySelector("[data-leaderboard-rows]");
  const status = leaderboard.querySelector("[data-leaderboard-status]");
  const caption = leaderboard.querySelector("[data-leaderboard-caption]");
  const currentDifficulty = leaderboard.querySelector("[data-current-difficulty]");
  const filters = [...leaderboard.querySelectorAll("[data-difficulty-filter]")];
  let historyStatus = "Leaderboard history will be added later.";

  try {
    localStorage.removeItem("memory-match-results");
  } catch (error) {
    console.error("Unable to clear saved leaderboard history.", error);
    historyStatus = "Saved leaderboard history could not be cleared and is not being displayed.";
  }

  function renderEmptyState(difficulty) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    const emptyState = document.createElement("div");
    const icon = document.createElement("span");
    const heading = document.createElement("strong");
    const detail = document.createElement("span");

    cell.colSpan = 5;
    cell.className = "leaderboard-empty-cell";
    emptyState.className = "leaderboard-empty";
    icon.className = "leaderboard-empty-icon";
    icon.setAttribute("aria-hidden", "true");
    icon.textContent = "✧";
    heading.textContent = `No ${DIFFICULTIES[difficulty].name} scores yet`;
    detail.textContent = "Scores and rankings will appear here when leaderboard history is added.";
    emptyState.append(icon, heading, detail);
    cell.append(emptyState);
    row.append(cell);
    rows.replaceChildren(row);
  }

  function renderEmptyBoard(difficulty) {
    filters.forEach((filter) => {
      const isSelected = filter.dataset.difficultyFilter === difficulty;
      filter.setAttribute("aria-pressed", String(isSelected));
    });

    caption.textContent = `${DIFFICULTIES[difficulty].name} difficulty leaderboard`;
    currentDifficulty.textContent = DIFFICULTIES[difficulty].name;
    status.textContent = historyStatus;
    renderEmptyState(difficulty);
  }

  filters.forEach((filter) => {
    filter.addEventListener("click", () => renderEmptyBoard(filter.dataset.difficultyFilter));
  });
  renderEmptyBoard("easy");
}

const exitButton = document.querySelector('[data-action="exit"]');
if (exitButton) {
  exitButton.addEventListener("click", () => {
    if (window.opener) {
      window.close();
      return;
    }
    showToast("Thanks for playing! You can close this browser tab to exit.");
  });
}

const setupForm = document.querySelector("[data-setup-form]");
if (setupForm) {
  const nameInput = setupForm.querySelector("[name='player-name']");
  const selectedLevel = document.querySelector("[data-selected-level]");
  const selectedBoard = document.querySelector("[data-selected-board]");
  const selectedPairs = document.querySelector("[data-selected-pairs]");

  function updateSelectedDifficulty() {
    const selectedInput = setupForm.querySelector("[name='difficulty']:checked");
    if (!selectedInput) {
      return;
    }

    const difficulty = DIFFICULTIES[selectedInput.value];
    selectedLevel.textContent = difficulty.name;
    selectedBoard.textContent = difficulty.board;
    selectedPairs.textContent = difficulty.pairs;
  }

  setupForm.querySelectorAll("[name='difficulty']").forEach((input) => {
    input.addEventListener("change", updateSelectedDifficulty);
  });
  nameInput.addEventListener("input", () => nameInput.setCustomValidity(""));
  setupForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const playerName = nameInput.value.trim();

    if (!playerName) {
      nameInput.setCustomValidity("Please enter your name.");
      nameInput.reportValidity();
      return;
    }

    const selectedInput = setupForm.querySelector("[name='difficulty']:checked");
    if (!selectedInput) {
      return;
    }

    sessionStorage.setItem("memory-match-player-name", playerName);
    sessionStorage.setItem("memory-match-difficulty", selectedInput.value);
    window.location.assign("/game.html");
  });
}

const resultsPage = document.querySelector("[data-game-results]");
if (resultsPage) {
  const status = resultsPage.querySelector("[data-result-status]");
  const resultsCard = resultsPage.querySelector("[data-results-card]");

  function showResultError(message, error) {
    console.error(message, error);
    status.textContent = message;
  }

  let serializedResult;
  try {
    serializedResult = sessionStorage.getItem("memory-match-last-result");
  } catch (error) {
    showResultError("Game results are unavailable in this browser.", error);
  }

  if (serializedResult === null) {
    status.textContent = "Your final stats will appear here after a completed game.";
  } else if (serializedResult !== undefined) {
    let result;
    try {
      result = JSON.parse(serializedResult);
    } catch (error) {
      showResultError("The saved game result could not be read.", error);
    }

    if (result !== undefined) {
      if (!isValidGameResult(result)) {
        showResultError(
          "The saved game result is incomplete or invalid.",
          new TypeError("Results must include playerName, difficulty, attempts, timeSeconds, score, pairsFound, and totalPairs."),
        );
      } else {
        resultsPage.classList.add("has-result");
        resultsCard.classList.add("has-result");
        resultsPage.querySelector("[data-result-complete]").hidden = false;
        resultsPage.querySelector("[data-result-kicker]").textContent = "A MOMENT TO CELEBRATE";
        resultsPage.querySelector("[data-result-title]").textContent = "Congratulations!";
        resultsPage.querySelector("[data-results-intro]").textContent =
          "Here’s your final score and game breakdown.";
        resultsPage.querySelector("[data-result-player]").textContent = result.playerName.trim();
        resultsPage.querySelector("[data-result-difficulty]").textContent =
          `${DIFFICULTIES[result.difficulty].name} · ${DIFFICULTIES[result.difficulty].board}`;
        resultsPage.querySelector("[data-result-attempts]").textContent =
          new Intl.NumberFormat().format(result.attempts);
        resultsPage.querySelector("[data-result-time]").textContent = formatTime(result.timeSeconds);
        resultsPage.querySelector("[data-result-pairs]").textContent =
          `${result.pairsFound} / ${result.totalPairs}`;
        resultsPage.querySelector("[data-result-score]").textContent =
          new Intl.NumberFormat().format(result.score);
        status.textContent = "Your completed game summary is ready.";
      }
    }

  }
}

const gamePage = document.querySelector("[data-memory-game]");
if (gamePage) {
  const status = gamePage.querySelector("[data-game-status]");

  try {
    const playerName = sessionStorage.getItem("memory-match-player-name");
    const difficultyKey = sessionStorage.getItem("memory-match-difficulty");
    if (typeof playerName === "string"
      && playerName.trim().length > 0
      && Object.prototype.hasOwnProperty.call(DIFFICULTIES, difficultyKey)) {
      const difficulty = DIFFICULTIES[difficultyKey];
      gamePage.querySelector("[data-game-player]").textContent = playerName.trim();
      gamePage.querySelector("[data-game-difficulty]").textContent = difficulty.name;
      gamePage.querySelector("[data-game-target]").textContent = String(difficulty.pairCount);
      gamePage.querySelector("[data-game-pairs]").textContent = `0 / ${difficulty.pairCount}`;
      status.textContent = `${difficulty.name} setup ready for ${playerName.trim()}. Gameplay will be connected from Python.`;
    } else {
      status.textContent = "Start from the setup page to choose a player name and difficulty.";
    }
  } catch (error) {
    console.error("Game setup is unavailable in this browser.", error);
    status.textContent = "Your game setup could not be loaded. Please return to setup.";
  }

  window.addEventListener("memory-match:complete", (event) => {
    const result = event.detail;
    if (!isValidGameResult(result)) {
      const error = new TypeError("A completed game must provide a valid result object.");
      console.error("Unable to open the results page for this game.", error);
      status.textContent = "The completed game result is invalid, so the results page could not be opened.";
      return;
    }

    try {
      sessionStorage.setItem("memory-match-last-result", JSON.stringify(result));
    } catch (error) {
      console.error("Unable to save this game's result for the results page.", error);
      status.textContent = "The completed game result could not be saved in this browser.";
      return;
    }

    window.location.assign("/results.html");
  });
}
