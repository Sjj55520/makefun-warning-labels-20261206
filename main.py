from pathlib import Path

# Contest entry text.
ENTRY = "CAUTION: Opening this foil bag of frozen peas with teeth voids your dental warranty and will scatter 400 green spheres under the fridge."


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
