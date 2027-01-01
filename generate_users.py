import sys
import csv

if len(sys.argv) != 2:
    print("Usage: python3 usergen.py names.txt")
    sys.exit(1)

writer = csv.writer(sys.stdout)

writer.writerow([
    "Full Name",
    "First.Last",
    "F.Last",
    "First.L",
    "FLast",
    "FirstL",
    "First_Last",
    "Last.First"
])

with open(sys.argv[1], encoding="utf-8") as file:
    for line in file:
        parts = line.strip().lower().split()

        if len(parts) < 2:
            continue

        first = parts[0]
        last = parts[-1]

        writer.writerow([
            line.strip(),
            f"{first}.{last}",
            f"{first[0]}.{last}",
            f"{first}.{last[0]}",
            f"{first[0]}{last}",
            f"{first}{last[0]}",
            f"{first}_{last}",
            f"{last}.{first}"
        ])
