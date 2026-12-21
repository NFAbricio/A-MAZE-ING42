"""Write the maze to the output file."""
from mazegen.maze import Maze
from utils.hex_utils import maze_to_hex_lines


def write_output(maze: Maze, path: str, filename: str) -> None:
    """Write hex rows, a blank line, entry, exit and the shortest path.

    `path` is the solution as a string of N/E/S/W letters.
    Raises OSError if the file cannot be written.
    """
    ex, ey = maze.entry
    sx, sy = maze.exit_position
    lines = maze_to_hex_lines(maze)
    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
        file.write("\n")
        file.write(f"{ex},{ey}\n")
        file.write(f"{sx},{sy}\n")
        file.write(path + "\n")
