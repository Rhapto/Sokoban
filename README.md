# Sokoban

Sokoban is a puzzle where you push crates around a warehouse and park each one on a marked goal. You can only push, never pull, and one wrong shove can lock a crate into a corner. This version runs in a tkinter window.

## Getting it running

You need Python 3.8 or newer. Most installers include tkinter; on Linux, install it with `sudo apt install python3-tk`.

Start the game from the folder that holds the `sokoban` package:

    python -m sokoban

## Playing

Use the arrow keys to walk. Walking into a crate pushes it one square, as long as the square beyond it is open. Walls and other crates stop both you and the crate.

Three keys matter beyond movement. `U` takes back your last step, including any push it made, and you can keep pressing it. `R` restarts the level from the beginning. `N` moves on once every crate is on a goal. The status line at the bottom shows the level number, your move count, and a reminder of these keys.

## Inside the code

The game is split so that the rules stand apart from the window. `game.py` holds the rules: where everything sits, what a push does, the undo history, and when a level counts as solved. It never imports tkinter, which means you can exercise the rules from a plain Python shell. `ui.py` is the opposite: it reads the game's state, draws it, and passes key presses along. `levels.py` contains nothing but the puzzle layouts, written as text. `config.py` sets the largest and smallest tile sizes, and `__main__.py` opens the window.

The modules depend in one direction only. `ui` relies on `game`, and `game` relies on `levels`. Nothing points back the other way.

## Designing a level

Each level is a list of strings in `levels.py`. Walls are `#`, goals are `.`, crates are `$`, and you start on `@`. A crate already on a goal shows as `*`, and you standing on a goal shows as `+`. Keep the rows roughly the same length. Any missing character becomes empty floor, so a ragged row won't crash the game, but it will look odd. Before you ship a new level, check that it has as many crates as goals. The game won't complain if it doesn't, and you'll just have an unsolvable puzzle.
