"""Sokoban rules: positions, pushing, undo, and level progression."""
from .levels import LEVELS


class Game:
    def __init__(self):
        self.level_index = 0
        self.load_level()

    def load_level(self):
        rows = LEVELS[self.level_index]
        self.walls, self.goals, self.boxes = set(), set(), set()
        self.player = None

        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                pos = (r, c)
                if ch == "#":
                    self.walls.add(pos)
                if ch in ".*+":
                    self.goals.add(pos)
                if ch in "$*":
                    self.boxes.add(pos)
                if ch in "@+":
                    self.player = pos

        self.num_rows = len(rows)
        self.num_cols = max(len(row) for row in rows)
        self.history = []
        self.moves = 0

    def is_won(self):
        return self.boxes == self.goals

    def move(self, dr, dc):
        """Try to step (dr, dc). Returns True if the player moved."""
        if self.is_won():
            return False
        r, c = self.player
        target = (r + dr, c + dc)

        if target in self.walls:
            return False

        snapshot = (self.player, frozenset(self.boxes))

        if target in self.boxes:
            beyond = (target[0] + dr, target[1] + dc)
            if beyond in self.walls or beyond in self.boxes:
                return False
            self.boxes.remove(target)
            self.boxes.add(beyond)

        self.history.append(snapshot)
        self.player = target
        self.moves += 1
        return True

    def undo(self):
        if not self.history:
            return False
        self.player, boxes = self.history.pop()
        self.boxes = set(boxes)
        self.moves -= 1
        return True

    def next_level(self):
        if self.is_won() and self.level_index < len(LEVELS) - 1:
            self.level_index += 1
            self.load_level()
            return True
        return False
