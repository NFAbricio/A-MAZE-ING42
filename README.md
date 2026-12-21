*This project has been created as part of the 42 curriculum by audgiova, fnunes-d.*

# A-Maze-ing

## Description

A-Maze-ing is a Python maze generator that reads its settings from a configuration file, creates a connected maze, writes the result to a text file, and displays it through an interactive terminal interface. The generated maze includes the recognizable **"42" pattern**, when the selected dimensions allow it, and supports two generation modes:

- `PERFECT=True`: generates a perfect maze, with no loops and exactly one valid route between any two connected cells.
- `PERFECT=False`: generates a playable maze with additional openings, creating loops and alternative routes instead of a single winding path.

The shortest route from the entry to the exit can be calculated and shown or hidden in the terminal. The interface also allows the user to generate another maze and change the wall colours while the program is running. A seed can be supplied to reproduce a generated layout.

## Instructions

### Requirements

- Python 3.10 or newer.
- `pip` for installing the project dependencies and build tools.

### Installation

Clone the repository and enter the project directory. A virtual environment is recommended:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
```

Install the project dependencies using the Makefile target:

```bash
make install
```

### Makefile

The Makefile automates the main development tasks:

| Target | Purpose |
| --- | --- |
| `make install` | Installs the project dependencies. |
| `make run` | Runs the main program. |
| `make debug` | Runs the program with Python's built-in debugger (`pdb`). |
| `make clean` | Removes temporary files and Python cache directories. |
| `make lint` | Runs `flake8` and `mypy` with the required project flags. |
| `make lint-strict` | Optional stricter check using `flake8` and `mypy --strict`. |

The required lint checks are equivalent to:

```bash
flake8 .
mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports \
    --disallow-untyped-defs --check-untyped-defs
```

The optional strict check is:

```bash
flake8 .
mypy . --strict
```

### Run the program

Pass the configuration file as the only command-line argument:

```bash
python3 a_maze_ing.py config.txt
```

The program reads the options, generates the maze, writes the configured output file, and opens the interactive terminal display. During execution, the user can regenerate the maze, show or hide the shortest path, rotate/change the wall colours, and quit the interface.

### Build the reusable package

Install the standard Python build frontend and build the package from the repository root:

```bash
python3 -m pip install --upgrade build
python3 -m build --outdir ./
```

The build artifacts (.whl and .tar.gz) are placed in the root directory (a source archive and/or a wheel, depending on the package configuration).

## Configuration File Format

The configuration file contains one `KEY=VALUE` pair per line. Lines beginning with `#` are treated as comments and ignored. The following example includes all settings used by this project:

```ini
# Maze dimensions, in cells
WIDTH=20
HEIGHT=15

# Entry and exit coordinates (x,y)
ENTRY=0,0
EXIT=19,14

# Generated maze output file
OUTPUT_FILE=maze.txt

# Generation mode
PERFECT=True

# Random seed for reproducible generation
SEED=42
```

| Key | Description | Example |
| --- | --- | --- |
| `WIDTH` | Maze width, measured in cells. | `WIDTH=20` |
| `HEIGHT` | Maze height, measured in cells. | `HEIGHT=15` |
| `ENTRY` | Entry cell coordinates in `(x,y)` format. | `ENTRY=0,0` |
| `EXIT` | Exit cell coordinates in `(x,y)` format. | `EXIT=19,14` |
| `OUTPUT_FILE` | Path/name of the generated maze file. | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Selects perfect (`True`) or looped/playable (`False`) generation. | `PERFECT=True` |
| `SEED` | Integer seed used to make random generation reproducible. | `SEED=42` |

`ENTRY` and `EXIT` must refer to different cells inside the configured maze dimensions. The selected maze dimensions must also be large enough for the requested `42` pattern; if they are too small, the pattern may be omitted and the program should report this.

### Output file

Each maze cell is represented by one hexadecimal digit. Its four bits indicate closed walls in the following order: North (bit 0), East (bit 1), South (bit 2), and West (bit 3). A set bit (`1`) means that the corresponding wall is closed; an unset bit (`0`) means that it is open. The grid is written one row per line. After a blank line, the file stores the entry coordinates, exit coordinates, and shortest path, using `N`, `E`, `S`, and `W`.

## Algorithm & Rationale

### Iterative Depth-First Search (DFS)

Maze generation uses an iterative Depth-First Search. The algorithm keeps a stack of cells to visit, marks cells as visited, and moves through randomly selected unvisited neighbours. When a cell has no unvisited neighbour left, the algorithm backtracks by removing the current cell from the stack.

Using an explicit stack avoids recursive function calls and therefore avoids Python's recursion-depth limit. The traversal builds a spanning-tree structure: every cell is connected, and no cycles are introduced during the initial generation. This is the basis for the `PERFECT=True` mode, where there is exactly one route through the maze between connected cells.

### Breadth-First Search (BFS)

Breadth-First Search is used to solve the maze. It explores reachable cells level by level using a queue, recording the predecessor of each visited cell. Since every move between neighbouring cells has the same cost, BFS finds a path with the minimum number of moves from the entry to the exit.

### Perfect and non-perfect modes

With `PERFECT=True`, the spanning-tree maze remains without loops. With `PERFECT=False`, the generator opens additional walls between neighbouring cells after the initial connected structure has been created. These extra openings introduce cycles and at least two independent route options, making the board more suitable for Pac-Man-style movement while keeping its corridors connected. This mode is also intended to keep the four corners and the centre open and to avoid unnecessary dead ends. The `42` pattern is formed by fully closed cells and is treated as a visual feature of the maze.

## Reusable Module (`mazegen`)

The maze-generation logic is provided as a reusable Python package named `mazegen`. It exposes the `MazeGenerator` class so another project can create a maze, access its generated grid, and request a solution without depending on the terminal interface or the text-file representation.

Example usage:

```python
from mazegen.MazeGenerator import MazeGenerator

# Create a 20 x 15 maze using a reproducible seed.
maze = MazeGenerator(width=20, height=15, seed=42)

# Access the generated maze structure.
print(maze.grade)

# Get a shortest path using Breadth-First Search.
shortest_path = maze.solve("bfs")
print(shortest_path)
```

The public structure is available through `maze.grade`, and `solve("bfs")` requests a BFS solution. The reusable package is organized in the `mazegen/` directory and can be built from the repository root with `python3 -m build`.

## Team & Project Management

This project was developed by **Audrey (audgiova)** and **Fabrício (fnunes-d)**. We divided the work according to the main areas of the project, while also assigning a few cross-cutting responsibilities explicitly. The main technical areas were maze logic and algorithms, configuration and command-line handling, and the terminal application with its documentation and user experience.

### Fabrício (fnunes-d): Maze Logic & Configuration Handling

Fabrício was responsible for the reusable maze-generation module and its core logic, as well as command-line argument parsing and configuration-file handling. His tasks included:

- Maze data structure and wall representation using bitmasks.
- Maze generation with iterative Depth-First Search (DFS).
- Maze solving with Breadth-First Search (BFS).
- Validation of connectivity, borders, and wall consistency.
- Additional openings for the `PERFECT=False` mode.
- Parsing command-line arguments and reading, parsing, and handling `config.txt`.

The maze-generation logic is part of the reusable **`mazegen/`** package. Configuration and command-line handling connect the user's settings to the generator.

### Audrey (audgiova): Terminal UI, Integration & Documentation

Audrey was responsible for the terminal user interface, integration between the application and reusable module, the visual decoration of the `42` pattern, and the initial documentation drafts. Her tasks included:

- Terminal visualization and interactive user interface.
- Integration of the reusable maze module with the application flow, generation, solving, and output operations.
- Visual decoration and presentation of the `42` pattern.
- Preparing the initial drafts of `README.md` and `LICENSE.md`.
- Coordinating the application-side presentation of the generated maze and its solution.

### Planning and workflow

We organized the work around the project's main areas so both contributors could make progress in parallel. Fabrício focused on the reusable maze generator, its algorithms and validations, as well as command-line argument parsing and `config.txt` handling. Audrey focused on the terminal interface, integration of the application with the generator, the visual decoration of the `42` pattern, and the initial drafts of `README.md` and `LICENSE.md`. Once the main parts were ready, we integrated the application flow and reviewed the result against the project requirements.

### What worked well

Dividing responsibilities by problem domain made ownership clear and allowed work on the maze logic and the terminal experience to progress in parallel. Keeping the generation logic in a reusable module also helped separate the core algorithms from configuration, output, and user interaction. The collaboration made it possible to combine these areas into one application while keeping each contributor focused on their assigned tasks.

### What could be improved

Future iterations could expand automated tests around invalid configurations, maze-size edge cases, wall coherence, and both generation modes. The interface contract and package documentation could also include more runnable examples and be updated alongside any API changes, so the implementation and documentation remain synchronized throughout development.

### Tools

- **Python 3.10+** for implementation.
- **Git and GitHub** for version control and collaboration.
- **Make** for repeatable development commands.
- **flake8** for style checks.
- **mypy** for static type checking.
- **Python virtual environments** for dependency isolation.

## Resources & AI Usage

### References

- [GeeksforGeeks - Iterative Depth First Traversal](https://www.geeksforgeeks.org/dsa/iterative-depth-first-traversal/) - reference for stack-based iterative DFS.
- [GeeksforGeeks - Breadth First Search (BFS)](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/) - reference for queue-based traversal and shortest paths in unweighted graphs.
- [W3Schools - Graphs Traversal](https://www.w3schools.com/dsa/dsa_algo_graphs_traversal.php) - overview of DFS and BFS graph traversal.
- [Python documentation - `collections`](https://docs.python.org/3/library/collections.html) - reference for queue-related data structures such as `deque`.
- [Python documentation - `random`](https://docs.python.org/3/library/random.html) - reference for reproducible pseudo-random generation using seeds.

### AI usage

AI assistance was used to help organize and refine this project documentation and to support the explanation of the DFS/BFS concepts described above. AI-generated suggestions were treated as support material, not as a substitute for understanding: the team is responsible for reviewing the content and validating that it matches the actual implementation.
