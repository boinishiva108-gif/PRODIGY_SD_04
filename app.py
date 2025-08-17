#!/usr/bin/env python3
"""
Sudoku Solver (Tkinter GUI)
- Enter a 9x9 Sudoku puzzle (digits 1–9, blank = empty)
- Click SOLVE to fill the grid using backtracking
- Includes: Validate, Clear
"""

import tkinter as tk
from tkinter import messagebox

GRID_SIZE = 9

# ------------------ Core Sudoku Logic ------------------ #
def is_valid(board, row, col, val):
    for i in range(GRID_SIZE):
        if board[row][i] == val or board[i][col] == val:
            return False
    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if board[r][c] == val:
                return False
    return True


def find_empty(board):
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if board[r][c] == 0:
                return r, c
    return None


def solve_sudoku(board):
    empty = find_empty(board)
    if not empty:
        return True
    r, c = empty

    for val in range(1, 10):
        if is_valid(board, r, c, val):
            board[r][c] = val
            if solve_sudoku(board):
                return True
            board[r][c] = 0
    return False


def check_board_valid(board):
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            val = board[r][c]
            if val == 0:
                continue
            board[r][c] = 0
            ok = is_valid(board, r, c, val)
            board[r][c] = val
            if not ok:
                return False
    return True


# ------------------ Tkinter GUI ------------------ #
class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver - Tkinter")
        self.entries = [[None for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

        # Make window fullscreen (or you can use root.geometry("900x700"))
        self.root.state("zoomed")  

        # Container
        frame = tk.Frame(root, padx=20, pady=20)
        frame.pack(expand=True)

        # Build grid of Entries
        vcmd = (root.register(self._validate_digit), "%P")
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                e = tk.Entry(
                    frame,
                    width=3,   # bigger width
                    justify="center",
                    font=("Segoe UI", 22),  # larger font
                    validate="key",
                    validatecommand=vcmd,
                )
                pad_x = (4, 4)
                pad_y = (4, 4)
                if c in (3, 6):
                    pad_x = (12, 4)
                if r in (3, 6):
                    pad_y = (12, 4)

                e.grid(row=r, column=c, padx=pad_x, pady=pad_y, ipady=8)
                self.entries[r][c] = e

        # Buttons
        btns = tk.Frame(root, pady=10)
        btns.pack()

        tk.Button(btns, text="Solve", width=12, font=("Segoe UI", 14), command=self.solve).grid(row=0, column=0, padx=10)
        tk.Button(btns, text="Validate", width=12, font=("Segoe UI", 14), command=self.validate).grid(row=0, column=1, padx=10)
        tk.Button(btns, text="Clear", width=12, font=("Segoe UI", 14), command=self.clear).grid(row=0, column=2, padx=10)

        # Status
        self.status = tk.Label(root, text="Enter numbers and click Solve.", fg="gray", font=("Segoe UI", 14))
        self.status.pack(pady=(10, 15))

    # --------------- Helpers --------------- #
    def _validate_digit(self, proposed):
        if proposed == "":
            return True
        return proposed.isdigit() and proposed != "0" and len(proposed) == 1

    def get_board(self):
        board = []
        for r in range(GRID_SIZE):
            row = []
            for c in range(GRID_SIZE):
                text = self.entries[r][c].get().strip()
                row.append(int(text) if text.isdigit() else 0)
            board.append(row)
        return board

    def set_board(self, board):
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                self.entries[r][c].delete(0, tk.END)
                val = board[r][c]
                if val != 0:
                    self.entries[r][c].insert(0, str(val))

    def highlight_invalid(self, board):
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                val = board[r][c]
                bg = "white"
                if val != 0:
                    board[r][c] = 0
                    if not is_valid(board, r, c, val):
                        bg = "#ffdddd"
                    board[r][c] = val
                self.entries[r][c].config(bg=bg)

    # --------------- Button Actions --------------- #
    def solve(self):
        board = self.get_board()

        if not check_board_valid(board):
            self.highlight_invalid(board)
            self.status.config(text="Invalid puzzle: fix highlighted cells.", fg="red")
            messagebox.showerror("Invalid Puzzle", "The current grid violates Sudoku rules.")
            return

        if solve_sudoku(board):
            self.set_board(board)
            for r in range(GRID_SIZE):
                for c in range(GRID_SIZE):
                    self.entries[r][c].config(bg="white")
            self.status.config(text="Solved!", fg="green")
        else:
            self.status.config(text="No solution found.", fg="red")
            messagebox.showwarning("No Solution", "This puzzle has no valid solution.")

    def validate(self):
        board = self.get_board()
        if check_board_valid(board):
            self.highlight_invalid(board)
            self.status.config(text="So far so good. No conflicts.", fg="green")
        else:
            self.highlight_invalid(board)
            self.status.config(text="Conflicts found. Check red cells.", fg="red")

    def clear(self):
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                self.entries[r][c].delete(0, tk.END)
                self.entries[r][c].config(bg="white")
        self.status.config(text="Cleared grid.", fg="gray")


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuApp(root)
    root.resizable(True, True)  # allow resizing
    root.mainloop()
