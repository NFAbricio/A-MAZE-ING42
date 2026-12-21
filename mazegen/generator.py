"""Maze generation: 42 logo, DFS carving and optional extra openings.

Coordinates used in this module:
  * "cell" coordinates (x, y): 0 <= x < maze.width, 0 <= y < maze.height
  * "grid" coordinates [gy][gx]: the expanded grid, size
    maze.grade_height x maze.grade_width (= 2 * size + 1). The cell
    (x, y) lives at grid[2 * y + 1][2 * x + 1]; the wall between two
    adjacent cells lives between them.

Grid values: WALL (1), PATH (0), LOGO (2).
"""
import random
import sys

from .maze import Maze

PATH = 0
WALL = 1
LOGO = 2

DIRECTIONS = [
    (0, -1),  # up
    (0, 1),   # down
    (-1, 0),  # left
    (1, 0),   # right
]


def generate_maze(maze: Maze, perfect: bool = True) -> list[tuple[int, int]]:
    """Run the whole pipeline. Call random.seed(...) before, if needed."""
    logo_pos = add_42_logo(maze)
    validate_entry_exit(maze)
    dfs_generator(maze)
    if not perfect:
        break_walls(maze)
    return logo_pos


def add_42_logo(maze: Maze) -> list[tuple[int, int]]:
    """Mark the "42" in the middle of the maze (before the DFS runs).

    Returns the grid positions (gy, gx) of the logo, or [] if the maze
    is too small to hold it.
    """
    pattern = [
        [1, 0, 1, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 0, 1, 1, 1],
        [0, 0, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 1, 1],
    ]
    pat_h = len(pattern)
    pat_w = len(pattern[0])

    # keep at least one free cell around the logo
    if maze.width < pat_w + 2 or maze.height < pat_h + 2:
        print("Warning: maze too small, the 42 pattern was not drawn.",
              file=sys.stderr)
        return []

    grid = maze.grade
    start_cx = (maze.width - pat_w) // 2
    start_cy = (maze.height - pat_h) // 2

    logo_cells = set()
    for y in range(pat_h):
        for x in range(pat_w):
            if pattern[y][x] == 1:
                logo_cells.add((start_cx + x, start_cy + y))

    logo_pos: list[tuple[int, int]] = []
    for cx, cy in logo_cells:
        gx, gy = 2 * cx + 1, 2 * cy + 1
        grid[gy][gx] = LOGO
        logo_pos.append((gy, gx))
        # also fill the wall between two neighbouring logo cells
        if (cx + 1, cy) in logo_cells:
            grid[gy][gx + 1] = LOGO
            logo_pos.append((gy, gx + 1))
        if (cx, cy + 1) in logo_cells:
            grid[gy + 1][gx] = LOGO
            logo_pos.append((gy + 1, gx))
    return logo_pos


def validate_entry_exit(maze: Maze) -> None:
    """Raise ValueError if entry/exit are invalid for this maze."""
    points = (("entry", maze.entry), ("exit", maze.exit_position))
    for name, (x, y) in points:
        if not (0 <= x < maze.width and 0 <= y < maze.height):
            raise ValueError(f"Invalid {name} {(x, y)}: outside the maze.")
        if maze.grade[2 * y + 1][2 * x + 1] == LOGO:
            raise ValueError(f"Invalid {name} {(x, y)}: inside the 42.")
    if maze.entry == maze.exit_position:
        raise ValueError("Entry and exit must be different cells.")


def dfs_generator(maze: Maze) -> None:
    """Carve a perfect maze (iterative DFS, no recursion limit issues)."""
    grid = maze.grade
    height = maze.grade_height
    width = maze.grade_width

    x, y = 1, 1
    grid[y][x] = PATH
    stack = [(x, y)]
    while stack:
        x, y = stack[-1]
        options = []
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx * 2, y + dy * 2
            if (0 < nx < width - 1 and 0 < ny < height - 1
                    and grid[ny][nx] == WALL):
                options.append((dx, dy))
        if options:
            dx, dy = random.choice(options)
            grid[y + dy][x + dx] = PATH
            grid[y + dy * 2][x + dx * 2] = PATH
            stack.append((x + dx * 2, y + dy * 2))
        else:
            stack.pop()


def _block_is_open(maze: Maze, bx: int, by: int) -> bool:
    """True if the 3x3 block of cells starting at (bx, by) is fully open."""
    grid = maze.grade
    for dy in range(3):
        for dx in range(3):
            gx = 2 * (bx + dx) + 1
            gy = 2 * (by + dy) + 1
            if dx < 2 and grid[gy][gx + 1] != PATH:
                return False
            if dy < 2 and grid[gy + 1][gx] != PATH:
                return False
    return True


def check_open_areas(maze: Maze) -> bool:
    """Return True if the maze has NO fully open 3x3 area of cells."""
    for by in range(maze.height - 2):
        for bx in range(maze.width - 2):
            if _block_is_open(maze, bx, by):
                return False
    return True


def _open_area_near(maze: Maze, cells: list[tuple[int, int]]) -> bool:
    """Same check as check_open_areas, but only around the given cells."""
    for cx, cy in cells:
        for by in range(max(0, cy - 2), min(cy, maze.height - 3) + 1):
            for bx in range(max(0, cx - 2), min(cx, maze.width - 3) + 1):
                if _block_is_open(maze, bx, by):
                    return True
    return False


def break_walls(maze: Maze) -> None:
    """Open extra walls (creates loops) for non-perfect mazes.

    Never touches the 42, never opens the outer border and undoes any
    opening that would create a 3x3 open area.
    """
    grid = maze.grade
    for _ in range(maze.width * maze.height):
        cx = random.randrange(maze.width)
        cy = random.randrange(maze.height)
        dx, dy = random.choice(DIRECTIONS)
        nx, ny = cx + dx, cy + dy

        if not (0 <= nx < maze.width and 0 <= ny < maze.height):
            continue
        # grid position of the wall between (cx, cy) and (nx, ny)
        wx, wy = cx + nx + 1, cy + ny + 1
        if grid[wy][wx] != WALL:
            continue  # already open, or part of the logo
        if (grid[2 * cy + 1][2 * cx + 1] != PATH
                or grid[2 * ny + 1][2 * nx + 1] != PATH):
            continue  # one of the cells belongs to the logo

        grid[wy][wx] = PATH
        if _open_area_near(maze, [(cx, cy), (nx, ny)]):
            grid[wy][wx] = WALL
