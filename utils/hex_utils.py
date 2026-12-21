from mazegen.generator import PATH
from mazegen.maze import Maze

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def cell_to_hex(maze: Maze, x: int, y: int) -> str:
    """Return the hex digit describing the walls of cell (x, y)."""
    grid = maze.grade
    gx, gy = 2 * x + 1, 2 * y + 1
    value = 0
    if grid[gy - 1][gx] != PATH:
        value |= NORTH
    if grid[gy][gx + 1] != PATH:
        value |= EAST
    if grid[gy + 1][gx] != PATH:
        value |= SOUTH
    if grid[gy][gx - 1] != PATH:
        value |= WEST
    return f"{value:X}"


def maze_to_hex_lines(maze: Maze) -> list[str]:
    """One string per maze row, one hex digit per cell."""
    return [
        "".join(cell_to_hex(maze, x, y) for x in range(maze.width))
        for y in range(maze.height)
    ]
