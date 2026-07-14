"""test_input.png의 실제 볼링 스코어시트를 Game 클래스로 재현하는 데모.

각 플레이어의 프레임 표기(예: "8/"=8핀 후 스페어, "X"=스트라이크, "9-"=9핀 후 미스)를
투구(roll) 시퀀스로 직접 옮겨 적었다. 괄호 안 주석은 스코어시트에 적힌 프레임 표기다.
"""

import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from game import Game

PLAYERS = {
    "David": {
        "rolls": [
            8, 2,      # 1: 8/
            9, 0,      # 2: 9-
            9, 1,      # 3: 9/
            10,        # 4: X
            7, 1,      # 5: 71
            10,        # 6: X
            6, 3,      # 7: 63
            10,        # 8: X
            6, 3,      # 9: 63
            10, 8, 0,  # 10: X 8-
        ],
        "expected": 148,
    },
    "Smith": {
        "rolls": [
            10,        # 1: X
            9, 1,      # 2: 9/
            7, 0,      # 3: 7-
            9, 1,      # 4: 9/
            10,        # 5: X
            10,        # 6: X
            8, 2,      # 7: 8/
            10,        # 8: X
            9, 1,      # 9: 9/
            9, 1, 7,   # 10: 9/(7)
        ],
        "expected": 188,
    },
    "Green": {
        "rolls": [
            4, 0,      # 1: 4-
            5, 0,      # 2: 5-
            8, 0,      # 3: 8-
            10,        # 4: X
            1, 8,      # 5: 18
            1, 0,      # 6: 1-
            6, 4,      # 7: 6/
            8, 0,      # 8: 8-
            9, 0,      # 9: 9-
            7, 1,      # 10: 71
        ],
        "expected": 89,
    },
    # Lazzari는 10번 프레임이 아직 비어 있어(공란) 게임이 완료되지 않았으므로 제외.
}


def main():
    print(f"{'플레이어':<10}{'계산된 점수':>12}{'스코어시트 값':>14}  결과")
    print("-" * 46)
    all_ok = True
    for name, data in PLAYERS.items():
        game = Game()
        for pins in data["rolls"]:
            game.roll(pins)
        actual = game.score()
        ok = actual == data["expected"]
        all_ok &= ok
        print(f"{name:<10}{actual:>12}{data['expected']:>14}  {'OK' if ok else 'MISMATCH'}")

    print()
    print("모두 일치" if all_ok else "불일치 있음")


if __name__ == "__main__":
    main()
