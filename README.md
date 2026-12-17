# ❌⭕ Tic-Tac-Toe — CLI, GUI & Minimax AI

A Python Tic-Tac-Toe project with two implementations: a procedural command-line game and an Object-Oriented Programming (OOP) application with a Tkinter graphical interface.

The GUI version also features an AI opponent powered by the **Minimax algorithm**, which searches possible game states to choose optimal moves.

---

## 📁 Repository Structure

```text
tactic-toe-python/
├── tic-tac-toe/                 # Version 1 — Command-line game
│   └── tictactoe.py
│
└── tic-tac-toe-v2/              # Version 2 — GUI + OOP
    ├── main.py                  # Application entry point
    ├── gui.py                   # Tkinter interface
    ├── game.py                  # Game rules and state management
    ├── player.py                # Player class
    ├── bot.py                   # Minimax AI opponent
    └── tests/
        └── test_bot.py          # AI unit tests
```

---

## 🖥️ Version 1 — Command Line

A lightweight game played directly in the terminal. Players choose a position using the numbered board:

```text
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
```

### Features

- 🎯 Player vs Player mode
- 🤖 Player vs Bot mode
- ✅ Input validation for non-numeric and out-of-range entries
- 🚫 Detection of already occupied positions
- 🏆 Automatic win and draw detection
- 🔄 Option to play another round

### How to Run

From the repository root:

```bash
cd tic-tac-toe
python tictactoe.py
```

**Requirements:** Python 3.10+ (no external dependencies).

---

## 🎮 Version 2 — GUI + OOP

A graphical version built with Tkinter and organized into separate classes and modules. It separates the user interface, game rules, player behavior, and bot decision-making.

### Features

- 🎯 Player vs Player mode
- 🤖 Player vs Bot mode
- 🧠 AI opponent using the Minimax algorithm
- 🏆 Win and draw detection
- 🖱️ Interactive clickable board
- 🔄 Restart functionality
- 💡 Modular OOP architecture

### How to Run

From the repository root:

```bash
cd tic-tac-toe-v2
python main.py
```

**Requirements:** Python 3.x and Tkinter (usually included with Python).

---

## 🧠 Minimax AI

The GUI version's bot uses **Minimax**, a recursive decision-making algorithm for two-player, turn-based games.

It evaluates possible future board states and chooses a move assuming both players make the best decisions available to them.

| Outcome from the bot's perspective | Score |
|---|---:|
| Bot wins | +1 |
| Opponent wins | -1 |
| Draw | 0 |

The bot aims to maximize the score, while the human opponent is treated as a minimizing player. This makes the bot play optimally in standard Tic-Tac-Toe: it can win when a winning line is available and block immediate threats.

---

## 🧪 Running Tests

The GUI version includes unit tests for the Minimax bot.

From the repository root:

```bash
cd tic-tac-toe-v2
python -m pip install pytest
python -m pytest tests -v
```

The tests check that the bot:

- Takes a winning move when one is available.
- Blocks an opponent's immediate winning move.
- Does not modify the original board while evaluating moves.

---

## 🔀 Version Comparison

| Feature | CLI | GUI + OOP |
|---|---|---|
| Interface | Terminal | Tkinter window |
| Architecture | Procedural | Object-oriented |
| Player vs Player | ✅ | ✅ |
| Player vs Bot | ✅ | ✅ |
| Minimax AI | — | ✅ |
| Input validation | ✅ | Click-based input |
| Restart / replay | ✅ | ✅ |
| Unit tests for AI | — | ✅ |

---

## 💡 Future Improvements

- 🎨 Highlight the winning combination on the GUI board.
- ⚡ Implement Alpha-Beta Pruning to improve search efficiency.
- 🎚️ Add selectable AI difficulty levels.
- 👤 Add player name input.
- 💾 Track scores across multiple rounds.

---

## 👨‍💻 Author

**Vidushan Pathirana**

GitHub: [@vidushan-ds](https://github.com/vidushan-ds)

⭐ If you find this project interesting, consider giving it a star!
