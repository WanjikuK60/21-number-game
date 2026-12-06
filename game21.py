"""
21 Number Game
--------------
Two players (you and the computer) count up from 1, taking turns.
On each turn you say 1, 2 or 3 numbers in a row.
Whoever is forced to say 21 LOSES.

Run it with:  python game21.py
"""

import random

TARGET = 21    # the number nobody wants to say
MAX_STEP = 3   # most numbers you can say in one turn


def ask_choice(prompt, valid):
    """Keep asking until the user types one of the numbers in `valid`."""
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and int(raw) in valid:
            return int(raw)
        options = ", ".join(str(v) for v in sorted(valid))
        print(f"  Please type one of: {options}")


def legal_steps(count):
    """How many numbers may be said next? Never more than what's left up to 21."""
    return list(range(1, min(MAX_STEP, TARGET - count) + 1))


def computer_move(count, hard):
    """
    The secret: if you always end your turn on a multiple of 4
    (4, 8, 12, 16, 20), your opponent is eventually forced to say 21.
    On hard mode the computer plays that strategy whenever it can.
    On easy mode it picks at random.
    """
    steps = legal_steps(count)
    if hard:
        step = (-count) % 4          # how far to the next multiple of 4
        if step in steps:
            return step
    return random.choice(steps)      # easy mode, or no winning move available


def play_round(hard, player_first):
    """Play one game. Returns True if the player wins."""
    count = 0
    player_turn = player_first

    while True:
        if player_turn:
            steps = legal_steps(count)
            hint = f"{steps[0]}-{steps[-1]}" if len(steps) > 1 else "only 1 left"
            step = ask_choice(f"\nCount is {count}. How many numbers will you say "
                              f"({hint})? ", steps)
        else:
            step = computer_move(count, hard)

        said = list(range(count + 1, count + step + 1))
        count += step
        speaker = "You" if player_turn else "Computer"
        print(f"{speaker} said: {', '.join(str(n) for n in said)}")

        if count >= TARGET:
            # Whoever just spoke said 21, so they lose.
            return not player_turn
        player_turn = not player_turn


def main():
    print(__doc__.split("Run it")[0])

    difficulty = ask_choice("Difficulty: 1 = easy, 2 = hard: ", [1, 2])
    hard = difficulty == 2
    wins = losses = 0

    while True:
        first = ask_choice("\nWho goes first? 1 = you, 2 = computer: ", [1, 2])
        if play_round(hard, player_first=(first == 1)):
            wins += 1
            print("\nThe computer said 21. You win!")
        else:
            losses += 1
            print("\nYou said 21. You lose!")
        print(f"Score: you {wins}, computer {losses}")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if not again.startswith("y"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
