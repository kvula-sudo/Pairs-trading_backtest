# Connect Four

## Summary

A terminal-based, two-player Connect Four game written in Python. Players take
turns dropping discs into a 7x6 grid, and the first to connect four discs
horizontally, vertically, or diagonally wins. The goals are a correct and
well-tested implementation of the rules, a clear text interface, and a project
that is easy to build and run with `make dev` and `make test`.

## Requirements

- The game should be a 2-player game where the players play against each other.
- The board should be 7 columns by 6 rows.
- Players should choose a column by typing a number from 1 to 7.
- The game should reject invalid input (non-numbers, out-of-range, full column).
- The game should detect a win horizontally, vertically, and diagonally.
- The game should detect a draw when the board is full.
- The board should be redrawn in the terminal after every move.
- The game should announce the winner and offer to play again.
- `make dev` should compile/run the game, and `make test` should run the tests.
- There should be automated tests for move placement, win detection, and draws.

## If there is time

- A single-player mode with a computer opponent.
- Colored discs in the terminal.
- A scoreboard that tracks wins across several rounds.
- Configurable board size.

## Timeline

- **Week 1:** Write the proposal, set up the repo and Makefile, and build a
  first prototype with the AI harness (board, drop disc, print board).
- **Week 2:** Implement win/draw detection and input validation; write the
  first unit tests; `make test` working.
- **Week 3:** Complete the game loop (play again, winner announcement), expand
  tests, and clean up the code.
- **Week 4:** Polish, update the README, and start on "If there is time"
  features such as the computer opponent.
