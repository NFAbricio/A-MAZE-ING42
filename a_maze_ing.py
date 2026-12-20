import random
import sys

from mazegen.maze import Maze
from mazegen.generator import generate_maze
from mazegen.solver import bfs_solve_maze
from utils.config_parser import ConfigError, parse_config
from utils.export_utils import write_output
from ui.renderer import print_visual_grid
from utils.hex_utils import maze_to_hex_lines
from ui.grid import hex_to_grid, init_grid
from ui.colors import ColorManager
from ui.ui_utils import clear_terminal

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python a_maze_ing.py config.txt")
        sys.exit(1)
    try:
        config = parse_config(sys.argv[1])

        if config.seed is not None:
            random.seed(config.seed)
        user_opt: int = 1
        c_mngr = ColorManager()
        show_path: bool = True
        while(user_opt != 4):
            clear_terminal()        
            if(user_opt == 1):
                maze = Maze(config.width, config.height,
                                config.entry, config.exit_position)
                generate_maze(maze, config.perfect)
                write_output(maze, "", config.output_file)
                hex_lines:list[list[int]] = hex_to_grid(maze_to_hex_lines(maze))
                v_grid = init_grid(hex_lines, config.height, config.width)
                solution_path = bfs_solve_maze(maze)[0]
                path=solution_path if show_path else None
                print_visual_grid(v_grid, c_mngr, maze.entry, maze.exit_position, path)
            elif (user_opt == 2):
                show_path = not show_path
                path=solution_path if show_path else None
                print_visual_grid(v_grid, c_mngr, maze.entry, maze.exit_position, path)
            elif (user_opt == 3):
                c_mngr.cycle_palette()
                print_visual_grid(v_grid, c_mngr, maze.entry, maze.exit_position, path)
            try:
                while True:
                    try:
                        print_visual_grid(v_grid, c_mngr, maze.entry, maze.exit_position, path)
                        user_opt = int(input("Choice (1-4)"))
                        if user_opt in range(1,5):
                            break
                    except ValueError:
                        clear_terminal() 
            except (KeyboardInterrupt, EOFError):
                break
    except (ConfigError, ValueError, OSError) as error:
        print(f"Error: {error}")
        sys.exit(1)

if __name__ == "__main__":
    main()