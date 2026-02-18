import pytest
from pole_chudes.game import PoleChudes

def test_guess_letter():
    game = PoleChudes("PYTHON")
    
    assert game.guess_letter("P") is True

def test_get_masked_word():
    game = PoleChudes("PYTHON")
    game.guess_letter("P")
    game.guess_letter("O")
 
    assert game.get_masked_word() == "P___O_"

def test_attempts_limit():
    game = PoleChudes("PYTHON")
    game.attempts_left = 2 

    game.guess_letter("A")
    game.guess_letter("B")

    assert game.attempts_left == 0

def test_game_won():
    game = PoleChudes("PYTHON")
    for letter in "PYTHON":
        game.guess_letter(letter)
    assert game.is_won() is True

def test_game_lost():
    game = PoleChudes("PYTHON")
    game.attempts_left = 2
    game.guess_letter("A")
    game.guess_letter("B")
    assert game.is_lost() is True
