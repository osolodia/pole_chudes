import pytest
from pole_chudes.game import PoleChudes

def test_guess_letter():
    game = PoleChudes("PYTHON")
    
    assert game.guess_letter("P") is True
