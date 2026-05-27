import kociemba
import json

center_colors = {
    "U": "y",
    "R": "o",
    "F": "g",
    "D": "w",
    "L": "r",
    "B": "b",
}


def convert_to_str(file: str) -> str:
    with open(file, "r") as f:
        content: dict[str, str] = json.load(f)
    notation: str = ""
    for val in content.values():
        notation += val
    return notation


str_notation: str = convert_to_str("kociemba_notation.json")
solved = kociemba.solve(str_notation)

print(solved)
