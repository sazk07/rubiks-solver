import kociemba
import json

# read values from notation.json
with open("notation.json", "r") as f:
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

with open("kociemba_notation.json", "w") as kocfile:
    json.dump(kociemba_content, kocfile)


def convert_to_str() -> str:
    with open("kociemba_notation.json", "r") as f:
        content: dict[str, str] = json.load(f)
    notation: str = ""
    for val in content.values():
        notation += val
    return notation


str_notation: str = convert_to_str()
solved = kociemba.solve(str_notation)

print(solved)
