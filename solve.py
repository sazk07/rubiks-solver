import kociemba
import json

center_colors = {
    "U": "g",
    "R": "y",
    "F": "o",
    "D": "r",
    "L": "w",
    "B": "b",
}

# read values from notation.json
# if value matches value in center_colors, write key string of center_colors as value to key in kociemba_notation.json that corresponds to key in notation.json

kociemba_content: dict[str, str] = {}
with open("notation.json", "r") as f:
    with open("kociemba_notation.json", "w") as kocfile:
        content: dict[str, str] = json.load(f)
        for ky, val in content.items():
            for ccky, ccval in center_colors.items():
                if val == ccval:
                    kociemba_content[ky] = ccky
        json.dump(kociemba_content, kocfile)


def convert_to_str() -> str:
    with open("kociemba_notation.json", "r") as f:
        content: dict[str, str] = json.load(f)
    notation: str = ""
    for val in content.values():
        notation += val
    print(notation)
    return notation


str_notation: str = convert_to_str()
solved = kociemba.solve(str_notation)

print(solved)
