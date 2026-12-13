from pathlib import Path

RATING = "★☆☆☆☆"
REVIEW = (
    "Died to the same pit eleven times, skipped my tragic backstory, "
    "looted my mother's house, then left me AFK facing a wall. "
    "Great controller. Terrible god. Would not respawn here again."
)


def build_entry() -> str:
    return " ".join((RATING, REVIEW))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
