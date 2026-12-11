from pathlib import Path

TEXT = (
    "Find undo before shortcuts, learn whose trust you hold, and log "
    "every surprise: day two begins with what day one remembers."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT, encoding="utf-8")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
