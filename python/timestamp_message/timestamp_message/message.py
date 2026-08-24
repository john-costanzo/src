from datetime import datetime
import sys


def message(text: str) -> None:
    """Write a timestamp and message to standard error."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {text}", file=sys.stderr)
