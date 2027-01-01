import sys

if len(sys.argv) != 3:
    print("Usage: python3 usergen.py names.txt FORMAT")
    sys.exit(1)

filename = sys.argv[1]
format_name = sys.argv[2]
seen = set()

with open(filename, encoding="utf-8") as file:
    for line in file:
        parts = line.strip().lower().split()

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

        if format_name not in formats:
            sys.exit("Invalid naming convention")

        username = formats[format_name]

        if username not in seen:
            print(username)
            seen.add(username)
