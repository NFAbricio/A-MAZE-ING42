# from mazegen.Maze import Maze

# def maze_to_hex(maze: Maze) -> list[list[str]]:

#     # sums the cells bit value and convert into hex

#     hex_value = list[list[str]] = []

#     grid = maze.grid
#     height = maze.height
#     width = maze.width

#     for y in range(0, height):
#         line: list[str] = [] #?
#         for x in range(0, height):
#             cur_y, cur_x = (y *2 + 1), (x * 2 + 1) #expand grid?
#             value = 0
#             if grid[cur_y - 1][cur_x] == 1:
#                 value += 1   # N
#             if grid[cur_y][cur_x + 1] == 1:
#                 value += 2   # E
#             if grid[cur_y + 1][cur_x] == 1:
#                 value += 4   # S
#             if grid[cur_y][cur_x - 1] == 1:
#                 value += 8   # W
#             line.append(hex(value)[2:].upper())
#         hex_value.append(line)

#     return hex_value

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