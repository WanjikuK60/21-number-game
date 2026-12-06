# 21 Number Game

A command-line game in Python. You and the computer take turns counting up from 1.
On each turn you say 1, 2 or 3 numbers in a row. Whoever has to say **21 loses**.

## Play

```
python game21.py
```

No libraries needed, just Python 3.

## Features

- **Easy mode:** the computer moves at random.
- **Hard mode:** the computer plays the winning strategy.
- Choose who goes first, and keep score across rounds.
- Invalid input is rejected without crashing.

## The trick

End your turn on a multiple of 4 (4, 8, 12, 16, 20) and your opponent is
eventually forced to say 21. The player who goes first can never reach 4,
so on hard mode you can only win by letting the computer go first.
