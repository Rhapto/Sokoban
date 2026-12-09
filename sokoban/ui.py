"""The tkinter window: drawing, key bindings, and status text."""
import tkinter as tk

from .config import MAX_H, MAX_TILE, MAX_W, MIN_TILE
from .game import Game
from .levels import LEVELS

KEYS = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}


class SokobanApp:
    def __init__(self, root):
        self.game = Game()
        root.minsize(320, 240)
        self.status = tk.Label(root, font=("Arial", 13))
        self.status.pack(side="bottom", pady=6)
        self.canvas = tk.Canvas(root, bg="#222222", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw())
        root.bind("<Key>", self.on_key)
        self.fit_canvas()
        self.draw()

    def fit_canvas(self):
        g = self.game
        tile = min(MAX_TILE, MAX_W // g.num_cols, MAX_H // g.num_rows)
        self.canvas.config(width=g.num_cols * tile, height=g.num_rows * tile)

    def on_key(self, event):
        k = event.keysym
        if k in KEYS:
            self.game.move(*KEYS[k])
        elif k in ("u", "U"):
            self.game.undo()
        elif k in ("r", "R"):
            self.game.load_level()
            self.fit_canvas()
        elif k in ("n", "N"):
            if self.game.next_level():
                self.fit_canvas()
        self.draw()

    def layout(self):
        """Tile size and offsets that fit the whole level and centre it.
        Recomputed on every draw, so resizing the window works."""
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w <= 1 or h <= 1:
            w = int(self.canvas.cget("width"))
            h = int(self.canvas.cget("height"))
        g = self.game
        tile = max(MIN_TILE, min(w // g.num_cols, h // g.num_rows))
        off_x = (w - g.num_cols * tile) // 2
        off_y = (h - g.num_rows * tile) // 2
        return tile, off_x, off_y

    def cell(self, pos, pad=0.0):
        """Pixel box of a cell. pad is a fraction of the tile size."""
        r, c = pos
        t = self.tile
        p = int(t * pad)
        x0 = self.off_x + c * t + p
        y0 = self.off_y + r * t + p
        return (x0, y0, x0 + t - 2 * p, y0 + t - 2 * p)

    def draw(self):
        cv, g = self.canvas, self.game
        cv.delete("all")
        self.tile, self.off_x, self.off_y = self.layout()
        line = max(1, self.tile // 24)

        for r in range(g.num_rows):
            for c in range(g.num_cols):
                cv.create_rectangle(*self.cell((r, c)), fill="#3a3a3a", outline="#333333")

        for pos in g.walls:
            cv.create_rectangle(*self.cell(pos), fill="#8b5a2b", outline="#5c3a1a")

        for pos in g.goals:
            cv.create_oval(*self.cell(pos, pad=0.37), fill="#e74c3c", outline="")

        for pos in g.boxes:
            color = "#2ecc71" if pos in g.goals else "#f1c40f"
            cv.create_rectangle(*self.cell(pos, pad=0.1), fill=color,
                                outline="black", width=line)

        cv.create_oval(*self.cell(g.player, pad=0.17), fill="#3498db",
                       outline="black", width=line)

        total = len(LEVELS)
        if g.is_won():
            if g.level_index < total - 1:
                text = f"Solved in {g.moves} moves! Press N for the next level."
            else:
                text = f"You beat every level! Last one took {g.moves} moves."
        else:
            text = (f"Level {g.level_index + 1}/{total}   Moves: {g.moves}   "
                    "Arrows: move   U: undo   R: restart")
        self.status.config(text=text)
