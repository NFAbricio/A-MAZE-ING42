import random
import sys

from mazegen.maze import Maze
from mazegen.generator import generate_maze
from utils.config_parser import ConfigError, parse_config
from utils.export_utils import write_output

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python a_maze_ing.py config.txt")
        sys.exit(1)
    try:
        config = parse_config(sys.argv[1])
        if config.seed is not None:
            random.seed(config.seed)
        maze = Maze(config.width, config.height,
                    config.entry, config.exit_position)
        generate_maze(maze, config.perfect)
        write_output(maze, "", config.output_file)
    except (ConfigError, ValueError, OSError) as error:
        print(f"Error: {error}")
        sys.exit(1)

    symbols = {0: " ", 1: "#", 2: "4"}
    for row in maze.grade:
        print("".join(symbols[c] * 2 for c in row))


if __name__ == "__main__":
    main()