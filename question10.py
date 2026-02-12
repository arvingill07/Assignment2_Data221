def find_lines_containing(filename, keyword):
    """
    Returns a list of (line_number, line_text) for lines that contain
    keyword (case-insensitive). Line numbers start at 1.
    """
    matches = []
    keyword = keyword.lower()

    with open(filename, "r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, start=1):
            if keyword in line.lower():
                matches.append((line_num, line.rstrip()))

    return matches

results = find_lines_containing("sample-file.txt", "lorem")

print(f"Number of matching lines: {len(results)}")

for line_num, text in results[:3]:
    print(f"{line_num}: {text}")
