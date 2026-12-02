import argparse
from collections import defaultdict

parser = argparse.ArgumentParser()
parser.add_argument("input_file")
parser.add_argument("--part2", action="store_true")
args = parser.parse_args()

mapping = {
    "r": {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6
    },
    "o": {
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
        "r": 5,
        "o": 6
    },
    "y": {
        "g": 1,
        "b": 2,
        "v": 3,
        "r": 4,
        "o": 5,
        "y": 6
    },
    "g": {
        "b": 1,
        "v": 2,
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6
    },
    "b": {
        "v": 1,
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }
}

part2_best = {
    "r": "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor"
}

distance = 0
current_position = "r"

with open(args.input_file, "rt") as input_text:
    instructions = input_text.read().strip()

if args.part2:
    counted = defaultdict(int)
    new_instructions = ""
    for position in instructions:
        counted[position] += 1
    for letter in part2_best[instructions[0]]:
        new_instructions += letter * counted[letter]
    instructions = new_instructions

for next_position in instructions:
    distance += mapping[current_position][next_position]
    current_position = next_position

print(distance)