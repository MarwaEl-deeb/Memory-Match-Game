## AI Prompt Logs

**Task 01:** Project README
> ***Prompt:*** Create a README file to illustrate this project's details.

> ***Used:*** An AI-generated README as a starting draft.

> ***Change:*** Added the README to describe the project.

---

**Task 02:** Player Name Validation
> ***Prompt:*** What other validation should I apply to the player name, besides rejecting empty names, requiring at least one letter and rejecting special characters?

> ***Used:*** The suggestions for a maximum length and for rejecting tabs inside the name.

> ***Change:*** Limited names to 15 characters and allowed only letters, numbers and spaces, which also rejects tabs inside the name.

---

**Task 03:** Card Class Design Review
> ***Prompt:*** Are there any design issues in my Card class implementation?

> ***Used:*** The suggestion to protect the card's state with read-only properties and to fix a misspelled name.

> ***Change:*** Made value, is_matched and is_shown protected attributes with read-only properties, to prevent accidental changes from outside the class.

---

**Task 04:** Game Class Review
> ***Prompt:*** Trace my Game class and find logic problems based on the game rules.

> ***Used:*** The same-card check, read-only properties and calculated values. I kept my own shuffle.

> ***Change:*** A card can't match itself now. Game state is protected, and remaining pairs and completion are calculated.

---

**Task 05:** Running Game Logic Review
> ***Prompt:*** Trace my Running Game class and find logic problems based on the game rules.

> ***Used:*** read-only properties, completed game is_matched check before is_revealed 

> ***Change:*** Saved the player's name instead of the `Player` object, fixed the order of the matched and revealed checks added the attempts, final_result as a property.

---

**Task 06:** Game Storage Logic Review
> ***Prompt:*** Evaluate my GameStorage class based on the game rules.

> ***Used:*** matching field names, handling of empty, type checking.

> ***Change:*** Updated the field names to player and score, rejected wrong value types, created the data folder if missing

---

**Task 07:** Generate code for Game Testing
> ***Prompt:*** genearte an interactive testing file for the game running.

> ***Change:*** add the new file `test_main.py`

---

**Task 08:** Testing the Game Logic
> ***Prompt:*** Generate testing code for the game classes and an interactive test of the whole game.

> ***Used:*** AI-generated test scripts and an interactive command line test.

> ***Change:*** Added the test files, including `test_main.py`, and used the errors to fix my code.

---

**Task 09:** Main Menu Screen
> ***Prompt:*** Generate the Main Menu screen with dark colors, and make the GUI simple but enhanced.

> ***Used:*** AI-generated Tkinter window, menu buttons and a shared theme file.

> ***Change:*** Added the main menu with New game, Leaderboard, How to play and Exit buttons.

---

**Task 10:** Theme and Decoration Changes
> ***Prompt:*** Customize the colors, and make the cards at the top static.

> ***Used:*** An updated `theme.py` and static card code.

> ***Change:*** Applied my own color choices, then removed the decorative cards from the menu.

---

**Task 11:** Game Setup Screen
> ***Prompt:*** Generate the game setup screen, without connecting it to the backend.

> ***Used:*** AI-generated name field, difficulty options and Start button.

> ***Change:*** Added `setup_screen.py`.

---

**Task 12:** Smoother Screen Styling
> ***Prompt:*** Make the setup screen smoother like this wireframe, and give the main menu rounded borders.

> ***Used:*** Rounded panels, headers and name field, and circular difficulty options.

> ***Change:*** Redrew both screens on a Canvas for rounded corners.

---

**Task 13:** Game Board Screen
> ***Prompt:*** Generate the next screen without connecting.

> ***Used:*** AI-generated card grid, statistics and control buttons.

> ***Change:*** Added `game_screen.py` with layouts for the three difficulty levels.

---

**Task 14:** Results Screen
> ***Prompt:*** Generate the next screen.

> ***Used:*** AI-generated final score, game details and navigation buttons.

> ***Change:*** Added `results_screen.py`.

---

**Task 15:** Leaderboard Screen
> ***Prompt:*** Generate the leaderboard screen.

> ***Used:*** AI-generated difficulty tabs and ranked table.

> ***Change:*** Added `leaderboard.py`.

---

**Task 16:** Debugging GUI Errors
> ***Prompt:*** I got `AttributeError` for `session` and `storage` in the game screen.

> ***Used:*** The explanation that both attributes had to be saved in `__init__`.

> ***Change:*** Added `self.session` and `self.storage` to the game screen.

---