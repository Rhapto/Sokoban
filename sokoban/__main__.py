"""Entry point: run with `python -m sokoban`."""
import tkinter as tk

from .ui import SokobanApp


def main():
    root = tk.Tk()
    root.title("Sokoban")
    SokobanApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
