import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bot import Bot


def test_bot_wins_when_possible():
    bot = Bot("O")

    board = [
        "O", "O", "_",
        "X", "X", "_",
        "_", "_", "_"
    ]

    move = bot.choose_move(board)

    assert move == 2


def test_bot_blocks_opponent():
    bot = Bot("O")

    board = [
        "X", "X", "_",
        "O", "_", "_",
        "_", "_", "_"
    ]

    move = bot.choose_move(board)

    assert move == 2


def test_bot_does_not_modify_original_board():
    bot = Bot("O")

    board = ["_"] * 9
    original_board = board.copy()

    bot.choose_move(board)

    assert board == original_board
