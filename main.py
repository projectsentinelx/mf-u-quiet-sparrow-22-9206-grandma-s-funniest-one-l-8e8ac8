import os

# Entry: "Grandma's Funniest One-Liner" (make.fun program/v1)
# Deliverable: one line, 1-120 UTF-8 characters, written to /output/entry.txt.
# Deterministic, offline. Judge weighs: grandma voice, joke lands, one read, fresh.

# Gate: 1-120 UTF-8 chars, not only whitespace, no trailing newline.
# Tie-break favors fewer bytes. Joke: grandma earnestly tries slang at bingo — double meaning on "no cap" (slang + bingo cap/limit).
LINE = (
    "dear, the girls say no cap. used it at bingo. beatrice fainted, i won $40. "
    "no cap on that either. love, nana"
)


def output_path():
    # The sandbox grants /output; fall back beside the script for local runs.
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        d = os.path.join(here, "output")
        os.makedirs(d, exist_ok=True)
        return os.path.join(d, "entry.txt")


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 120, "gate: 1-120 characters"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
