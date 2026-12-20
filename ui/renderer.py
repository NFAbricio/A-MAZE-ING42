from .colors import ColorManager
import shutil

def print_visual_grid(
    v_grid: list[list[int]], 
    color_manager: ColorManager,
    start: tuple[int, int] | None = None,
    end: tuple[int, int] | None = None,
    path: list[tuple[int, int]] | None = None
) -> None:
    # 1. Obtém o conjunto de coordenadas visuais do caminho 🗺️
    if not v_grid:
        return
    path_points = set(path) if path else set()
    wall_color = color_manager.current_palette.wall_color
    logo_color = color_manager.current_palette.logo_color
    path_color = color_manager.current_palette.path_color
    entry_color = color_manager.current_palette.entry_color
    exit_color = color_manager.current_palette.exit_color

    start = (start[1] * 2 + 1, start[0] * 2 + 1) if start else None
    end = (end[1] * 2 + 1, end[0] * 2 + 1) if end else None

    maze_width = len(v_grid[0]) * 2
    term_width = shutil.get_terminal_size().columns
    padding = max(0, (term_width - maze_width) // 2)
    pad_str = " " * padding
    # 2. Percorre a matriz e desenha cada caractere 🖨️
    for r, row in enumerate(v_grid):
        line_chars = []
        for c, cell in enumerate(row):
            if (r, c) == start:
                line_chars.append(color_manager.colorize("◆◆", entry_color))
            elif (r, c) == end:
                line_chars.append(color_manager.colorize("◆◆", exit_color))
            elif (r,c) in path_points:
                line_chars.append(color_manager.colorize("▓▓", path_color))
            elif cell == 1:
                line_chars.append(color_manager.colorize("██", wall_color))
            elif cell == 2:
                line_chars.append(color_manager.colorize("██", logo_color))
            else:
                line_chars.append("  ")
        print(pad_str + "".join(line_chars))