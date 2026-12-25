"""Write the empty mug's 3 PM refill text to /output/entry.txt."""

import os

TEXT = (
    "3 PM. Day 1 empty: it's been six minutes. Your cursor's stopped, "
    "I'm running on a coffee ring, and morale is next. Refill me. "
    "Oat milk, please."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
