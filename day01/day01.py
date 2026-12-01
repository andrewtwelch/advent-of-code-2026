import argparse
from collections import defaultdict

parser = argparse.ArgumentParser()
parser.add_argument("input_file")
parser.add_argument("--least", action="store_true")
args = parser.parse_args()

id_counts = defaultdict(int)

with open(args.input_file, "rt") as input_text:
    for line in input_text:
        id_counts[line.strip()] += 1

sorted_id_counts = sorted(id_counts.items(), key=lambda x:x[1], reverse=True)

top3 = [int(sorted_id[0]) for sorted_id in (sorted_id_counts[-3:] if args.least else sorted_id_counts[:3])]
result = top3[0] * top3[1] * top3[2]
print(result)