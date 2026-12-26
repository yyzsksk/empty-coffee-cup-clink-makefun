from pathlib import Path

TEXT = (
    "3 PM. You've stirred my emptiness with a spoon three times. "
    "The clinking is not a beverage. Refill me before you add imaginary sugar."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
