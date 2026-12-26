from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = "He typed for a full minute, watched the three dots vanish, then sent “ok”—my group chat has had commitment issues since 2019."


def main() -> None:
    """Write the competition one-liner to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
