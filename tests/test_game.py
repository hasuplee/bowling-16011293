from game import Game


def roll_many(game, times, pins):
    for _ in range(times):
        game.roll(pins)


def test_all_gutter_game_scores_zero():
    game = Game()
    roll_many(game, 20, 0)

    assert game.score() == 0


def test_all_ones_scores_twenty():
    game = Game()
    roll_many(game, 20, 1)

    assert game.score() == 20


def test_one_spare_scores_bonus_of_next_roll():
    game = Game()
    game.roll(5)
    game.roll(5)  # spare: frame 1 = 10 + next roll(3) = 13
    game.roll(3)
    roll_many(game, 17, 0)  # frame 2 = 3, frames 3-10 = 0

    assert game.score() == 16


def test_one_strike_scores_bonus_of_next_two_rolls():
    game = Game()
    game.roll(10)  # strike: frame 1 = 10 + next two rolls(3, 4) = 17
    game.roll(3)
    game.roll(4)  # frame 2 = 7
    roll_many(game, 16, 0)  # frames 3-10 = 0

    assert game.score() == 24


def test_perfect_game_scores_three_hundred():
    game = Game()
    roll_many(game, 12, 10)  # 12 strikes: 10 frames + 2 bonus rolls in frame 10

    assert game.score() == 300


def test_spare_in_tenth_frame_gets_one_bonus_roll():
    game = Game()
    roll_many(game, 18, 0)  # frames 1-9 = 0
    game.roll(5)
    game.roll(5)  # spare in frame 10
    game.roll(3)  # bonus roll

    assert game.score() == 13


def test_strike_in_tenth_frame_gets_two_bonus_rolls():
    game = Game()
    roll_many(game, 18, 0)  # frames 1-9 = 0
    game.roll(10)  # strike in frame 10
    game.roll(3)
    game.roll(4)  # two bonus rolls

    assert game.score() == 17
