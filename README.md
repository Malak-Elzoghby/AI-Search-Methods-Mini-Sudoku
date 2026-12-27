# Mini Sudoku AI Solver – Search Methods Visualizer

An interactive **4×4 Sudoku solver** built with Python and Streamlit. The project demonstrates how different Artificial Intelligence search strategies explore possible states to find a valid Sudoku solution.

Choose a search algorithm, adjust the animation speed, and watch the board update as the solver explores its search space.

## Features

- Interactive 4×4 Sudoku board.
- Three built-in Sudoku puzzles.
- Five search strategies:
  - Breadth-First Search (BFS)
  - Depth-First Search (DFS)
  - Iterative Deepening Depth-First Search (IDDFS)
  - Greedy Best-First Search
  - A* Search
- Live visualization of the solving process.
- Adjustable animation speed.
- Displays the selected method, visited-node count, elapsed time, and current cell.
- **New Puzzle** and **Reset** controls.

## Search Algorithms

| Algorithm | How it explores states |
|---|---|
| **BFS** | Uses a queue to explore states level by level. |
| **DFS** | Uses a stack to explore one path deeply before backtracking. |
| **IDDFS** | Repeats depth-limited DFS with an increasing depth limit. |
| **Greedy Best-First** | Prioritizes states using a heuristic: the number of empty cells. |
| **A\*** | Prioritizes states using `f(n) = g(n) + h(n)`, where `g(n)` is the number of moves made and `h(n)` is the number of empty cells. |

## Sudoku Rules

The application uses a **4×4 Sudoku** board:

- Fill each row with the numbers 1–4 without repetition.
- Fill each column with the numbers 1–4 without repetition.
- Each 2×2 subgrid must contain the numbers 1–4 without repetition.
- Empty cells are represented internally by `0`.

## Tech Stack

- **Python**
- **Streamlit** – interactive web interface
- **`heapq`** – priority queues for informed search
- **`collections.deque`** – queue implementation for BFS

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-search-methods-mini-sudoku.git
cd ai-search-methods-mini-sudoku
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

Streamlit will start a local server and print a URL (usually `http://localhost:8501`) that you can open in your browser.

## Project Structure

```text
ai-search-methods-mini-sudoku/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Use

1. Launch the application.
2. Select a search method from the dropdown menu.
3. Adjust the animation speed.
4. Click **Solve** to watch the algorithm work.
5. Click **New Puzzle** to load another built-in puzzle.
6. Click **Reset** to restore the current puzzle to its initial state.

## Learning Objectives

This project provides a practical demonstration of:

- State-space representation.
- Constraint checking and valid-state generation.
- Uninformed search algorithms (BFS, DFS, and IDDFS).
- Informed search algorithms (Greedy Best-First and A*).
- Heuristic-based search and priority queues.
- Visualizing algorithm behavior in an interactive application.

## Notes

- The application currently supports **4×4 Sudoku only**.
- The puzzles are predefined in `app.py`.
- Search performance depends on the selected algorithm and puzzle.
- The node count and elapsed time are displayed during the solving process; they can be used to observe and compare runs.

## Author

**1. Malak Khaled ElZoghby**

**2. Eman Ahmed Elbahnasy**

**3. Zeinab Ahmed Abdullah**

**4. Ibtesam Basem Muhammed**

 AI and Search Methods Project
