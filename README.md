# Sudoku Generator and Solver

A Python desktop app I built for a school computer science project. Use Play to generate a 9 x 9 puzzle and choose how many cells to start with blank. Use Solver to enter a puzzle and see a solution.

## Run locally

Open a terminal in this folder with Python and Tk installed.

```sh
python -m pip install -r requirements.txt
python main.py
```

## How it works

The generator uses randomized backtracking to fill a valid grid, then removes cells according to the difficulty slider. The solver tries legal digits in each blank cell and backtracks when a choice leads to a dead end. It checks rows, columns, and 3 x 3 boxes. The generator does not check that each puzzle has a unique solution.

- `main.py` opens the menu.
- `genarator.py` generates puzzles and runs Play mode.
- `solver.py` checks and solves entered puzzles.
