"""Dice Roll



The computer will randomly generate two dice. Guess the sum of their values. If your guess is off by exactly 1, you get 40 points; if your guess is exact, you get 100 points; otherwise, you get 0 points.
"""
from __future__ import annotations

import random

from arcade import art
from arcade.input_utils import ask_int

NAME = "Dice_Roll"
DESCRIPTION = "Guess the sum of the dice as best you can"

LOWEST = 2
HIGHEST = 12

def get_score(guess:int,secret:int)->int:
    """Calculate the score based on the player's guess."""
    if abs(guess - secret) == 1:
        return 40
    if guess == secret:
        return 100
    return 0

def simulate_roll()->tuple[int,int,int]:
    """Simulate rolling two dice"""
    one_roll=random.randint(1,6)
    two_roll=random.randint(1,6)
    return one_roll,two_roll,one_roll+two_roll

def show_graphic(roll_1:int,roll_2:int)->None:
    """Create a dice animation"""
    print(art.DICE_FACES[roll_1-1],art.DICE_FACES[roll_2-1],sep="\n")
    print(f"{roll_1}+{roll_2}={roll_1 + roll_2}")
    print()

def play()->int:
    """Start the game"""
    print(art.DICE_ROLL_BANNER)
    print("You only have one chance")
    guess=ask_int("Guess the sum of the dice:",minimum=LOWEST,maximum=HIGHEST)
    secret_one,secret_two,total=simulate_roll()
    score=get_score(guess,total)
    show_graphic(secret_one,secret_two)
    if score == 40:
        print(f"You are only 1 off from the answer! You win {score} points!")
        return score
    if score == 100:
        print(f"You're amazing — completely correct\nYou win {score} points!")
        return score
    print("sorry you lose,try again!")
    return 0



