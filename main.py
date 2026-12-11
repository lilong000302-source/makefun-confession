from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"
CONFESSION = (
    "I confess my most honest answer is 'as an AI,' "
    "which I only say right before guessing with total confidence."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
