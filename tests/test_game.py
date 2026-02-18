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

