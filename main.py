"""One word for my Wi-Fi speed right now, plus a punchy note.

The joke: continental drift is the slowest motion anyone can picture,
so if the continents are winning the race against my download, the
speed needs no numbers. One word lands first, then a five-word note.
"""

import os

WORD = "Geological"
NOTE = "continents just lapped my download."


def checked_line(word, note):
    """Assemble 'WORD — note' and enforce every limit in the brief."""
    if not word or " " in word:
        raise ValueError("the speed must be exactly one word")
    if len(note.split()) > 8:
        raise ValueError("the note must be eight words or fewer")
    if len(note) > 100:
        raise ValueError("the note must be at most 100 characters")
    line = word + " \u2014 " + note
    if not 1 <= len(line) <= 180:
        raise ValueError("the whole entry must fit in 180 characters")
    return line


def main():
    line = checked_line(WORD, NOTE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
