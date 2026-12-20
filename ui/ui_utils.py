import sys

def clear_terminal() -> None:
	sys.stdout.write("\033[H\033[2J\033[3J\033[?25l")
	sys.stdout.flush()