from .colors import ColorManager

def print_visual_grid(
    v_grid: list[list[int]], 
    color_manager: ColorManager,
    start: tuple[int, int] | None = None,
    end: tuple[int, int] | None = None,
    path: list[tuple[int, int]] | None = None
) -> None:
    # 1. Obtém o conjunto de coordenadas visuais do caminho 🗺️
    path_points = set(path) if path else set()
    wall_color = color_manager.current_palette.wall_color

    start = (start[1] * 2 + 1, start[0] * 2 + 1) if start else None
    end = (end[1] * 2 + 1, end[0] * 2 + 1) if end else None
    # 2. Percorre a matriz e desenha cada caractere 🖨️
    for r, row in enumerate(v_grid):
        line_chars = []
        for c, cell in enumerate(row):
            if (r, c) == start:
                line_chars.append(color_manager.colorize("█", ColorManager.ENTRY_COLOR))
            elif (r, c) == end:
                line_chars.append(color_manager.colorize("█", ColorManager.EXIT_COLOR))
            elif (r,c) in path_points:
                line_chars.append(color_manager.colorize("█", ColorManager.PATH_COLOR))
            elif cell == 1:
                line_chars.append(color_manager.colorize("█", wall_color))
            else:
                line_chars.append(" ")
        print("".join(line_chars))