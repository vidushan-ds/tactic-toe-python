# 🎮 Tic Tac Toe — Python, OOP & Minimax AI

A Tic Tac Toe game built with Python, Object-Oriented Programming (OOP), and Tkinter. Play against another human or challenge an AI opponent powered by the **Minimax algorithm**.

## 🚀 Features

- 🎯 **Player vs Player** — Play against another human.
- 🤖 **Player vs Bot** — Challenge the computer.
- 🧠 **Minimax AI** — The bot evaluates possible future moves and selects an optimal move.
- 🏆 **Win Detection** — Automatically identifies winning combinations.
- 🤝 **Draw Detection** — Detects when the board is full without a winner.
- 🖱️ **Interactive GUI** — User-friendly interface built with Tkinter.
- 🔄 **Restart Functionality** — Start a new game whenever you want.
- 🧱 **Object-Oriented Architecture** — Organized using classes and separate modules.
- 🧪 **Unit Testing** — Tests AI move selection and board preservation using pytest.

## 🧠 AI Implementation — Minimax Algorithm

The computer opponent uses the **Minimax algorithm**, a decision-making algorithm commonly used in two-player, turn-based games.

The algorithm explores possible future game states and evaluates them:

| Game outcome | Score |
|---|---:|
| AI wins | +1 |
| Opponent wins | -1 |
| Draw | 0 |

The AI tries to maximize its score, while assuming the human opponent will make moves that minimize it.

This allows the bot to:
- Identify opportunities to win.
- Block the opponent's winning moves.
- Avoid moves that lead to a loss.
- Play optimally in standard Tic Tac Toe.

## 🧱 Project Structure

```text
tic-tac-toe-v2/
│
├── main.py                 # Application entry point
├── gui.py                  # Tkinter interface and screen management
├── game.py                 # Core game logic
├── player.py               # Player class
├── bot.py                  # AI opponent using Minimax
│
├── assets/                 # Game assets
│
└── tests/
    └── test_bot.py         # Minimax bot unit tests
```

## ⚙️ Requirements

- Python 3.x
- Tkinter
- pytest (for running tests)

Tkinter is generally included with standard Python installations.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/vidushan-ds/tactic-toe-python.git
```

### 2. Navigate to the GUI project directory

```bash
cd tactic-toe-python/tic-tac-toe-v2
```

### 3. Run the game

```bash
python main.py
```

## 🧪 Running Tests

Install pytest:

```bash
pip install pytest
```

Run the tests from inside the `tic-tac-toe-v2` directory:

```bash
python -m pytest tests -v
```

The tests cover:
- AI winning when a winning move is available.
- AI blocking an opponent's winning move.
- Ensuring the original board is not modified during move evaluation.

## 🛠️ Technologies Used

- **Python** — Main programming language.
- **Object-Oriented Programming** — Code organization and modularity.
- **Tkinter** — Graphical user interface.
- **Minimax Algorithm** — AI decision-making.
- **Pytest** — Unit testing.
- **Git & GitHub** — Version control and project management.

## 💡 Future Improvements

- 🎨 Highlight the winning line on the board.
- ⚡ Implement Alpha-Beta Pruning to optimize the AI search.
- 👤 Add player name input on the start screen.
- 💾 Implement score tracking across multiple rounds.
- 🎚️ Add difficulty levels for the AI opponent.

## 👨‍💻 Author

**Vidushan Pathirana**

GitHub: [@vidushan-ds](https://github.com/vidushan-ds)

⭐ If you like this project, consider giving it a star!