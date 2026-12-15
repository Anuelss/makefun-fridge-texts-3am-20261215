"""The Fridge Texts at 3AM — one short line, written to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "3:07am. you've opened me five times hoping new food moved in. "
    "it's still condiments, one brave egg, and me. please pick one of us"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() and "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    assert out.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()
