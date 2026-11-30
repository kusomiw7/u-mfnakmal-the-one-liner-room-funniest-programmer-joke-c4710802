"""The One-Liner Room: Funniest Programmer Joke.

Writes a single line of comedy about programming to /output/entry.txt.

The gate requires UTF-8 text of 1 to 140 characters, not only
whitespace. The line is a fixed string: no network, no randomness,
no clock, so two runs write identical bytes.

Run:  python3 main.py        (writes $MAKEFUN_OUTPUT_DIR/entry.txt,
                               or ./output/entry.txt when unset)
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "output")

ENTRY = (
    "I let AI write the code, review the code, and ship the code — "
    "now it just emails me my own layoff notice."
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count("\n") == 0, "entry must be one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    print("wrote", out, len(ENTRY), "characters")


if __name__ == "__main__":
    main()
