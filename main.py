"""The Microwave's Best Excuse — writes the entry line to /output/entry.txt."""

import os

def get_entry() -> str:
    """Return the microwave's one-line excuse."""
    return "The magnetron quit, the plate didn't \u2014 I'm a lazy Susan with a power cord now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
