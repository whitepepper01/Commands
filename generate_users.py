import sys

def generate_variations(first, last):
    first_lower = first.lower()
    last_lower = last.lower()

    variations = [
        f"{first_lower}.{last_lower}",          # 1. First.Last
        f"{first_lower[0]}.{last_lower}",        # 2. FirstInitial.Last
        f"{first_lower}.{last_lower[0]}",        # 3. First.LastInitial
        f"{first_lower[0]}.{last_lower[0]}",     # 4. FirstInitial.LastInitial
        f"{first_lower}{last_lower}",            # 5. FirstLast (no separator)
        f"{first_lower}_{last_lower}",           # 6. FirstLast with underscore
        f"{last_lower}.{first_lower}"            # 7. Last.First
    ]
    return variations

def main():
    input_file = 'input.txt'
    output_file = 'output.txt'

    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 2:
                continue  # Skip invalid lines
            first = parts[0]
            last = ' '.join(parts[1:])
            variations = generate_variations(first, last)
            for var in variations:
                outfile.write(var + '\n')

if __name__ == '__main__':
    main()
