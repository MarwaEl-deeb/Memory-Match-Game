const themeToggle = document.querySelector("[data-theme-toggle]");
const toast = document.querySelector("[data-toast]");
const themeColor = document.querySelector('meta[name="theme-color"]');
const savedTheme = localStorage.getItem("memory-match-theme");
const DIFFICULTIES = {
  easy: { name: "Easy", board: "3 × 4", pairs: "6 pairs" },
  medium: { name: "Medium", board: "4 × 4", pairs: "8 pairs" },
  hard: { name: "Hard", board: "4 × 6", pairs: "12 pairs" },
};
const DEMO_RESULTS = [
  { playerName: "Lina", difficulty: "easy", attempts: 9, timeSeconds: 52, score: 1200 },
  { playerName: "Maya", difficulty: "easy", attempts: 10, timeSeconds: 52, score: 1200 },
  { playerName: "Omar", difficulty: "easy", attempts: 12, timeSeconds: 67, score: 1080 },
  { playerName: "Noor", difficulty: "easy", attempts: 11, timeSeconds: 78, score: 960 },
  { playerName: "Sami", difficulty: "medium", attempts: 15, timeSeconds: 96, score: 1680 },
  { playerName: "Lina", difficulty: "medium", attempts: 16, timeSeconds: 91, score: 1620 },
  { playerName: "Omar", difficulty: "medium", attempts: 17, timeSeconds: 112, score: 1540 },
  { playerName: "Maya", difficulty: "medium", attempts: 18, timeSeconds: 128, score: 1430 },
  { playerName: "Noor", difficulty: "hard", attempts: 25, timeSeconds: 170, score: 2480 },
  { playerName: "Sami", difficulty: "hard", attempts: 28, timeSeconds: 178, score: 2320 },
  { playerName: "Lina", difficulty: "hard", attempts: 26, timeSeconds: 210, score: 2190 },
  { playerName: "Omar", difficulty: "hard", attempts: 31, timeSeconds: 195, score: 2070 },
];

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
  const demoBadge = leaderboard.querySelector("[data-demo-badge]");
  const filters = [...leaderboard.querySelectorAll("[data-difficulty-filter]")];
  let usingDemoResults = false;
  let results;

  function showLoadError(message, error) {
    console.error(message, error);
    status.textContent = message;
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 5;
    cell.className = "leaderboard-error";
    cell.textContent = message;
    row.append(cell);
    rows.replaceChildren(row);
  }

  function readResults() {
    let savedResults;
    try {
      savedResults = localStorage.getItem("memory-match-results");
    } catch (error) {
      showLoadError("Saved scores are unavailable in this browser.", error);
      return null;
    }

    if (savedResults === null) {
      usingDemoResults = true;
      return DEMO_RESULTS;
    }

    let parsedResults;
    try {
      parsedResults = JSON.parse(savedResults);
    } catch (error) {
      showLoadError("Saved scores could not be read. Please check the stored results.", error);
      return null;
    }

    if (!Array.isArray(parsedResults)) {
      showLoadError("Saved scores have an invalid format.", new TypeError("Expected an array of results."));
      return null;
    }

    const invalidIndex = parsedResults.findIndex((result) => !isValidResult(result));
    if (invalidIndex !== -1) {
      showLoadError(
        `Saved score ${invalidIndex + 1} is incomplete or invalid.`,
        new TypeError("Leaderboard results must include playerName, difficulty, attempts, timeSeconds, and score."),
      );
      return null;
    }

    return parsedResults;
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
    detail.textContent = "Complete a game to claim the first place on this board.";
    emptyState.append(icon, heading, detail);
    cell.append(emptyState);
    row.append(cell);
    rows.replaceChildren(row);
  }

  function renderResults(difficulty) {
    filters.forEach((filter) => {
      const isSelected = filter.dataset.difficultyFilter === difficulty;
      filter.setAttribute("aria-pressed", String(isSelected));
    });

    caption.textContent = `${DIFFICULTIES[difficulty].name} difficulty leaderboard`;
    currentDifficulty.textContent = DIFFICULTIES[difficulty].name;
    status.textContent = usingDemoResults
      ? "Sample scores preview the table. Completed game results will replace them."
      : "Ranked by score; ties go to faster times, then fewer attempts.";
    const rankedResults = results
      .filter((result) => result.difficulty === difficulty)
      .sort((first, second) =>
        second.score - first.score
        || first.timeSeconds - second.timeSeconds
        || first.attempts - second.attempts
        || first.playerName.localeCompare(second.playerName));

    if (rankedResults.length === 0) {
      renderEmptyState(difficulty);
      return;
    }

    const fragment = document.createDocumentFragment();
    rankedResults.forEach((result, index) => {
      const row = document.createElement("tr");
      const rank = document.createElement("th");
      const playerCell = document.createElement("td");
      const player = document.createElement("span");
      const attempts = document.createElement("td");
      const time = document.createElement("td");
      const score = document.createElement("td");

      rank.scope = "row";
      rank.className = `rank-cell${index < 3 ? ` rank-${index + 1}` : ""}`;
      rank.textContent = String(index + 1);
      player.className = "player-name";
      player.textContent = result.playerName;
      playerCell.append(player);
      attempts.className = "numeric-cell";
      attempts.textContent = String(result.attempts);
      time.className = "numeric-cell time-cell";
      time.textContent = formatTime(result.timeSeconds);
      score.className = "score-cell";
      score.textContent = new Intl.NumberFormat().format(result.score);
      row.append(rank, playerCell, attempts, time, score);
      fragment.append(row);
    });

    rows.replaceChildren(fragment);
  }

  results = readResults();
  if (results !== null) {
    demoBadge.hidden = !usingDemoResults;
    filters.forEach((filter) => {
      filter.addEventListener("click", () => renderResults(filter.dataset.difficultyFilter));
    });
    renderResults("easy");
  }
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

    const difficulty = DIFFICULTIES[selectedInput.value];
    sessionStorage.setItem("memory-match-player-name", playerName);
    sessionStorage.setItem("memory-match-difficulty", selectedInput.value);
    showToast(`${playerName}, your ${difficulty.name} game is ready. The game board is the next step.`);
  });
}
