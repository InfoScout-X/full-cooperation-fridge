"""The 2 AM Fridge Excuse.

Gate: /output/entry.txt, UTF-8, 1-100 characters.
"""

import os

ENTRY = 'I ate nothing. The 2 a.m. version of you has my full cooperation.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 100
    assert len(ENTRY.split()) < 15
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Thirteen words: a flat denial, then the fridge admits it is an accomplice, not a guard.
