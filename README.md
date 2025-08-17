# Sudoku Solver (Tkinter)

A desktop Sudoku solver built with **Python (Tkinter)**.  
Enter a 9×9 puzzle and click **Solve** to complete it using a **backtracking algorithm**. Includes **Validate**, **Clear**, and **Load Sample** actions.

---

## Features

- GUI grid with input validation (only digits 1–9)
- Backtracking solver with instant results
- Validate current entries for rule conflicts
- Clear grid or load a sample puzzle
- No external dependencies (pure standard library)

---

## How to Run

```bash
python sudoku_app.py
Requires Python 3.8+ with Tkinter (included in standard Python on most systems).

>>How it Works
The solver uses classic backtracking:

Find the next empty cell.

Try digits 1–9 that obey Sudoku rules (row, column, 3×3 box).

Recurse forward; backtrack when a dead-end is reached.

Stop when the grid has no empty cells.

>>Project Structure
bash
Copy
Edit
.
├─ sudoku_app.py     # Tkinter GUI + solver
├─ README.md
├─ requirements.txt
└─ .gitignore
>>Notes
If the puzzle has conflicts, the app highlights the offending cells in red.

The “Load Sample” button fills a valid, solvable puzzle to try.
```
