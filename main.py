from os import environ
from pathlib import Path

ENTRY = 'CAUTION: Opening this foil bag of frozen peas with teeth voids your dental warranty and will scatter 400 green spheres under the fridge.'


def deliver() -> str:
    text = " ".join(ENTRY.strip().split())
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    print(deliver())
