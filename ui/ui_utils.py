import sys
from .colors import ColorManager


RESET: str = "\033[0m"
RED: str = "\033[1;91m"
GREEN: str = "\033[1;92m"


def clear_terminal() -> None:
    sys.stdout.write("\033[H\033[2J\033[3J\033[?25l")
    sys.stdout.flush()


def status_label(enabled: bool) -> str:
    if enabled:
        return f"{GREEN}ON{RESET}"
    return f"{RED}OFF{RESET}"


def print_terminal(show_path: bool, color_manager: ColorManager) -> None:
    print(f"\n Path display: {status_label(show_path)}\n",
          f"Palette: {color_manager.current_palette.theme_color}"
          f"{color_manager.current_palette.name}{RESET}\n",
          f"\n{GREEN}>> MENU{RESET}")
