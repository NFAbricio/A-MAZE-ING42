"""Parser for the maze configuration file (one KEY=VALUE per line)."""
from dataclasses import dataclass

MANDATORY_KEYS = ("WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE",
                  "PERFECT")
OPTIONAL_KEYS = ("SEED",)


class ConfigError(Exception):
    """Raised when the configuration file is missing or invalid."""


@dataclass
class Config:
    width: int
    height: int
    entry: tuple[int, int]
    exit_position: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None


def _to_int(key: str, value: str, line_no: int) -> int:
    try:
        return int(value)
    except ValueError:
        raise ConfigError(
            f"line {line_no}: {key} must be an integer, got '{value}'"
        ) from None


def _to_point(key: str, value: str, line_no: int) -> tuple[int, int]:
    parts = [p.strip() for p in value.split(",")]
    if len(parts) != 2:
        raise ConfigError(
            f"line {line_no}: {key} must look like x,y, got '{value}'"
        )
    return (_to_int(key, parts[0], line_no),
            _to_int(key, parts[1], line_no))


def _to_bool(key: str, value: str, line_no: int) -> bool:
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    raise ConfigError(
        f"line {line_no}: {key} must be True or False, got '{value}'"
    )


def _read_pairs(path: str) -> dict[str, tuple[str, int]]:
    """Return {KEY: (value, line_number)} from the file."""
    try:
        with open(path, encoding="utf-8") as file:
            lines = file.readlines()
    except OSError as error:
        raise ConfigError(f"cannot read '{path}': {error.strerror}") from None

    pairs: dict[str, tuple[str, int]] = {}
    for line_no, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ConfigError(f"line {line_no}: expected KEY=VALUE")
        key, value = line.split("=", 1)
        key, value = key.strip().upper(), value.strip()
        if key not in MANDATORY_KEYS + OPTIONAL_KEYS:
            raise ConfigError(f"line {line_no}: unknown key '{key}'")
        if key in pairs:
            raise ConfigError(f"line {line_no}: duplicated key '{key}'")
        if not value:
            raise ConfigError(f"line {line_no}: {key} has no value")
        pairs[key] = (value, line_no)
    return pairs


def _check_point(name: str, point: tuple[int, int],
                 width: int, height: int) -> None:
    x, y = point
    if not (0 <= x < width and 0 <= y < height):
        raise ConfigError(
            f"{name} {point} is outside the maze ({width}x{height})"
        )


def parse_config(path: str) -> Config:
    """Read and validate the config file. Raises ConfigError on problems."""
    pairs = _read_pairs(path)

    missing = [key for key in MANDATORY_KEYS if key not in pairs]
    if missing:
        raise ConfigError(f"missing key(s): {', '.join(missing)}")

    width = _to_int("WIDTH", *pairs["WIDTH"])
    height = _to_int("HEIGHT", *pairs["HEIGHT"])
    if width < 1 or height < 1:
        raise ConfigError("WIDTH and HEIGHT must be positive")

    entry = _to_point("ENTRY", *pairs["ENTRY"])
    exit_position = _to_point("EXIT", *pairs["EXIT"])
    _check_point("ENTRY", entry, width, height)
    _check_point("EXIT", exit_position, width, height)
    if entry == exit_position:
        raise ConfigError("ENTRY and EXIT must be different cells")

    output_file = pairs["OUTPUT_FILE"][0]
    perfect = _to_bool("PERFECT", *pairs["PERFECT"])

    seed = None
    if "SEED" in pairs:
        seed = _to_int("SEED", *pairs["SEED"])

    return Config(width, height, entry, exit_position, output_file,
                  perfect, seed)
