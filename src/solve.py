import kociemba
import json
import os

# Get the directory where solve.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# read values from notation.json
with open(os.path.join(BASE_DIR, "notation.json"), "r") as f:
    content: dict[str, str] = json.load(f)

# The center sticker of each face defines its color in Kociemba notation
center_colors = {
    content["U5"]: "U",
    content["R5"]: "R",
    content["F5"]: "F",
    content["D5"]: "D",
    content["L5"]: "L",
    content["B5"]: "B",
}

# Map each sticker to its face letter
kociemba_content: dict[str, str] = {}
for ky, val in content.items():
    kociemba_content[ky] = center_colors[val]

with open(os.path.join(BASE_DIR, "kociemba_notation.json"), "w") as kocfile:
    json.dump(kociemba_content, kocfile)


def convert_to_str() -> str:
    with open(os.path.join(BASE_DIR, "kociemba_notation.json"), "r") as f:
        content: dict[str, str] = json.load(f)
    notation: str = ""
    for val in content.values():
        notation += val
    return notation

def main():
    str_notation: str = convert_to_str()
    solved = kociemba.solve(str_notation)
    print(solved)

if __name__ == "__main__":
    main()

