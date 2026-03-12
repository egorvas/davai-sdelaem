"""
Unit tests for the trigger-phrase detection logic in bot.py.
Run: pytest test_bot.py
"""

import pytest
from bot import _starts_with_trigger


# --------------------------------------------------------------------------- #
# Messages that SHOULD be deleted
# --------------------------------------------------------------------------- #
SHOULD_DELETE = [
    # Russian – various cases
    "давай сделаем это",
    "Давай Сделаем кофе",
    "ДАВАЙ СДЕЛАЕМ план",
    # Russian – extra whitespace between words
    "давай  сделаем что-нибудь",
    # Spanish – various cases
    "vamos a hacer algo",
    "Vamos A Hacer esto",
    "VAMOS A HACER un plan",
    # Spanish – extra whitespace
    "vamos  a  hacer  algo",
    # English – let's do
    "let's do this",
    "Let's Do It",
    "LETS DO something",       # without apostrophe
    "let's  do  it",
    # English – let's make
    "let's make a plan",
    "Let's Make Something",
    "LETS MAKE it",
]

# --------------------------------------------------------------------------- #
# Messages that should NOT be deleted
# --------------------------------------------------------------------------- #
SHOULD_NOT_DELETE = [
    # Phrase appears in the middle, not at the start
    "okay, давай сделаем это",
    "sure, vamos a hacer algo",
    "yeah, let's do it",
    # Unrelated messages
    "Hello, world!",
    "Привет!",
    "Hola!",
    # Empty / whitespace only
    "",
    "   ",
    # Almost-matching phrases
    "давай",
    "сделаем что-нибудь",
    "vamos",
    "a hacer",
    "let's",
    "let's go",
    "let us do it",
]


@pytest.mark.parametrize("text", SHOULD_DELETE)
def test_should_delete(text):
    assert _starts_with_trigger(text), f"Expected deletion for: {text!r}"


@pytest.mark.parametrize("text", SHOULD_NOT_DELETE)
def test_should_not_delete(text):
    assert not _starts_with_trigger(text), f"Expected NO deletion for: {text!r}"
