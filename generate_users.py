import argparse

parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument(
    "-f", "--format",
    choices=["first.last", "f.last", "first.l",
             "flast", "firstl", "first_last", "last.first"],
    default="first.last"
)
args = parser.parse_args()

seen = set()

with open(args.file) as file:
    for line in file:
        parts = line.lower().strip().split()

        if len(parts) < 2:
            continue

        first, last = parts[0], parts[-1]

        formats = {
            "first.last": f"{first}.{last}",
            "f.last": f"{first[0]}.{last}",
            "first.l": f"{first}.{last[0]}",
            "flast": f"{first[0]}{last}",
            "firstl": f"{first}{last[0]}",
            "first_last": f"{first}_{last}",
            "last.first": f"{last}.{first}"
        }

        username = formats[args.format]

        if username not in seen:
            print(username)
            seen.add(username)
