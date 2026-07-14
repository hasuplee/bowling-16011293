import pytest

from game import Game


def roll_many(game, times, pins):
    for _ in range(times):
        game.roll(pins)


def test_거터_게임의_점수는_0이다():
    game = Game()
    roll_many(game, 20, 0)

    assert game.score() == 0


def test_모두_1핀이면_20점이다():
    game = Game()
    roll_many(game, 20, 1)

    assert game.score() == 20


def test_스페어의_보너스는_다음_투구_1회이다():
    game = Game()
    game.roll(5)
    game.roll(5)  # 스페어: 1프레임 = 10 + 다음 투구(3) = 13
    game.roll(3)
    roll_many(game, 17, 0)  # 2프레임 = 3, 3~10프레임 = 0

    assert game.score() == 16


def test_스트라이크의_보너스는_다음_투구_2회이다():
    game = Game()
    game.roll(10)  # 스트라이크: 1프레임 = 10 + 다음 두 투구(3, 4) = 17
    game.roll(3)
    game.roll(4)  # 2프레임 = 7
    roll_many(game, 16, 0)  # 3~10프레임 = 0

    assert game.score() == 24


def test_퍼펙트_게임의_점수는_300이다():
    game = Game()
    roll_many(game, 12, 10)  # 12회 스트라이크: 10프레임 + 10프레임 보너스 2회

    assert game.score() == 300


def test_10번_프레임_스페어는_보너스_1회만_받는다():
    game = Game()
    roll_many(game, 18, 0)  # 1~9프레임 = 0
    game.roll(5)
    game.roll(5)  # 스페어
    game.roll(3)  # 보너스 1회

    assert game.score() == 13


def test_10번_프레임_스트라이크는_보너스_2회를_받는다():
    game = Game()
    roll_many(game, 18, 0)  # 1~9프레임 = 0
    game.roll(10)  # 스트라이크
    game.roll(3)
    game.roll(4)  # 보너스 2회

    assert game.score() == 17


@pytest.mark.parametrize(
    "rolls, expected",
    [
        (
            # David: 8/ 9- 9/ X 71 X 63 X 63 X8-
            [8, 2, 9, 0, 9, 1, 10, 7, 1, 10, 6, 3, 10, 6, 3, 10, 8, 0],
            148,
        ),
        (
            # Smith: X 9/ 7- 9/ X X 8/ X 9/ 9/(7)
            [10, 9, 1, 7, 0, 9, 1, 10, 10, 8, 2, 10, 9, 1, 9, 1, 7],
            188,
        ),
        (
            # Green: 4- 5- 8- X 18 1- 6/ 8- 9- 71
            [4, 0, 5, 0, 8, 0, 10, 1, 8, 1, 0, 6, 4, 8, 0, 9, 0, 7, 1],
            89,
        ),
    ],
)
def test_실제_스코어시트의_최종_점수와_일치한다(rolls, expected):
    game = Game()
    for pins in rolls:
        game.roll(pins)

    assert game.score() == expected
