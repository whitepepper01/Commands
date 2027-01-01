import sys

if len(sys.argv) != 2:
    print("Usage: python3 generate_users.py names.txt")
    sys.exit(1)

seen = set()

with open(sys.argv[1]) as f:
    for line in f:
        parts = line.strip().lower().split()

        if len(parts) < 2:
            continue

        first = parts[0]
        last = parts[-1]
        username = f"{first}.{last}"

        if username in seen:
            print(f"Duplicate account: {username}", file=sys.stderr)
            continue

        seen.add(username)
        print(username)
