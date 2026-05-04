from collections import namedtuple

# High-level data structure for code findings
Definition = namedtuple('Definition', ['name', 'type', 'line', 'file'])

# ANSI Color Codes for terminal UI
class Colors:
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    RESET = "\033[0m"
