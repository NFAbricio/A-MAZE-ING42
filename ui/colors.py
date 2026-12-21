from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ColorPalette:
    """Represents sets of ANSI escape codes for walls and accents"""

    name: str
    wall_color: str
    path_color: str
    logo_color: str
    entry_color: str
    exit_color: str
    theme_color: str


class ColorManager:
    """Manages ANSI terminal color palettes and cycling states"""

    RESET: str = "\033[0m"
    BOLD: str = "\033[1m"

    # Static colors for funcional markers
    ENTRY_COLOR: str = "\033[92m"  # Bright Green
    EXIT_COLOR: str = "\033[91m"  # Bright Red
    PATH_COLOR: str = "\033[93m"  # Bright Yellow
    FORTY_TWO_COLOR: str = "\033[95m"  # Bright Magenta

    def __init__(self) -> None:
        """Initialize available palettes and the default active palette."""
        self._palettes: List[ColorPalette] = [
            ColorPalette(
                name="Arctic Frost",
                wall_color="\033[34m",
                path_color="\033[96m",
                entry_color="\033[92m",
                exit_color="\033[91m",
                logo_color="\033[97m",
                theme_color="\033[96m"
            ),
            ColorPalette(
                name="Crimson Ember",
                wall_color="\033[31m",
                path_color="\033[93m",
                entry_color="\033[96m",
                exit_color="\033[97m",
                logo_color="\033[33m",
                theme_color="\033[91m"
            ),
            ColorPalette(
                name="Toxic Acid",
                wall_color="\033[32m",
                path_color="\033[95m",
                entry_color="\033[97m",
                exit_color="\033[91m",
                logo_color="\033[93m",
                theme_color="\033[92m"
            ),
            ColorPalette(
                name="Synthwave",
                wall_color="\033[35m",
                path_color="\033[96m",
                entry_color="\033[92m",
                exit_color="\033[93m",
                logo_color="\033[97m",
                theme_color="\033[95m"
                ),
            ColorPalette(
                name="Amber Noir",
                wall_color="\033[90m",
                path_color="\033[93m",
                entry_color="\033[92m",
                exit_color="\033[91m",
                logo_color="\033[97m",
                theme_color="\033[93m"
            ),
        ]
        self._current_index: int = 0

    @property
    def current_palette(self) -> ColorPalette:
        """Return the currently selected color palette."""
        return self._palettes[self._current_index]

    def cycle_palette(self) -> int:
        """Cycle to the next wall color palette and return it."""
        self._current_index = (self._current_index + 1) % len(self._palettes)
        return self._current_index

    def colorize(self, text: str, color_code: str) -> str:
        """Wrap text with the given ANSI color and append the reset code."""
        return f"{color_code}{text}{self.RESET}"
