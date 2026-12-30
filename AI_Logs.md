## **AI Prompet Logs**

**Task 01:** Creating Project Readme
> create readme file to illustrates this project details

---

**Task 02:** Creating the main page GUI (Main Menu Web Page)
> create a main menue oage for memory match game that three buttons Start new game, View leaderborad and exit game button, and add theme switch icon with an interactive design

---

**Task 03:** Creating the Game Setup web page
> create the second page that for the player to enter its name and shows the game Difficulty level and the Start Game button

---

**Task 04:** Creating the LeaderBoard web page
> create the lesderborad page that rank the players by score within each difficulty that shows Rank, Player, Attemps, Time, Score

---

**Task 05:** Create the Game Result web page
> genearte the game results page the contain final score , player name, difficulty level, Number of attempts, time and pairs and the Play again button

---

**Task 06:** Creating the Game main web Page
> generate the game play page that contain the time, attemps, pairs out of the whole number that decided based on the selected difficulty level, score and the restart and main menue buttons

---

**Task 07:** Convert the website into a Desktop App
> create the web version into desktop version with the same design and smooth buttons and containers

---

**Task 08:** Player Name Validation
> ***Prompt:*** What other validation should I apply to the player name, besides rejecting empty names, requiring at least one letter and rejecting special characters?

> ***Used:*** The suggestions for a maximum length and for rejecting tabs inside the name.

> ***Change:*** Limited names to 15 characters and allowed only letters, numbers and spaces, which also rejects tabs inside the name.

---

**Task 09:** Card Class Design Review
> ***Prompt:*** Are there any design issues in my Card class implementation?

> ***Used:*** The suggestion to protect the card's state with read-only properties and to fix a misspelled name.

> ***Change:*** Made value, is_matched and is_shown protected attributes with read-only properties, to prevent accidental changes from outside the class.

---

**Task 10:** Game Class Review
> ***Prompt:*** Trace my Game class and find logic problems based on the game rules.

> ***Used:*** The same-card check, read-only properties and calculated values. I kept my own shuffle.

> ***Change:*** A card can't match itself now. Game state is protected, and remaining pairs and completion are calculated.

---

**Task 11:** Running Game Logic Review
> ***Prompt:*** Trace my Running Game class and find logic problems based on the game rules.

> ***Used:*** read-only properties, completed game is_matched check before is_revealed 

> ***Change:*** Saved the player's name instead of the `Player` object, fixed the order of the matched and revealed checks added the attempts, final_result as a property.

---

**Task 12:** Game Storage Logic Review
> ***Prompt:*** Evaluate my GameStorage class based on the game rules.

> ***Used:*** matching field names, handling of empty, type checking.

> ***Change:*** Updated the field names to player and score, rejected wrong value types, created the data folder if missing

---

**Task 13:** Generate code for Game Testing
> ***Prompt:*** genearte an interactive testing file for the game running.

> ***Change:*** add the new file `test_main.py`

---