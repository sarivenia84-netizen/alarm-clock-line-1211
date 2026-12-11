"""Write the entry for u-gemsen-the-alarm-clock-believed-it-f144d353."""

from pathlib import Path

ENTRY_LINE = "Parsed 'five more minutes' as a calendar invite. You're busy till Thursday."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the entry as exact UTF-8 bytes and verify the saved content."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_LINE.encode("utf-8"))
    if OUTPUT_PATH.read_bytes() != ENTRY_LINE.encode("utf-8"):
        raise RuntimeError("entry.txt content verification failed")


if __name__ == "__main__":
    main()
