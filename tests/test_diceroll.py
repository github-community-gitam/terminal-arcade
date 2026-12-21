from arcade.games import Dice_Roll
def test_exact_guess():
    assert Dice_Roll.get_score(8,8)==100

def test_low_one_guess():
    assert Dice_Roll.get_score(7,8)==40

def test_high_one_guess():
    assert Dice_Roll.get_score(9,8)==40

def test_low_two_guess():
    assert Dice_Roll.get_score(6,8)==0

def test_high_two_guess():
    assert Dice_Roll.get_score(10,8)==0

def test_least_value_guess():
    assert Dice_Roll.get_score(2,2)==100

def test_maximum_value_guess():
    assert Dice_Roll.get_score(12,12)==100

def test_maximum_value_gap_guess():
    assert Dice_Roll.get_score(2,12)==0

def fixed_roll():
    return 3,5,8

def test_play_exact_guess(fake_input,monkeypatch):
    fake_input(["8"])
    monkeypatch.setattr(Dice_Roll,"simulate_roll",fixed_roll)
    score = Dice_Roll.play()
    assert score==100