ENTRY = (
    "CAUTION: Opening this foil bag of frozen peas with teeth voids your "
    "dental warranty and will scatter 400 green spheres under the fridge."
)


def main() -> None:
    print(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
