#read the file (as lines)
with open("sample-file.txt") as f:
    lines = f.readlines()

#near duplicates: lowercase + remove whitespace + remove punctuation
punctuation = '.,!?;:,"/()-'

normalized_to_original = {}

for i in range(len(lines)):
    original_line = lines[i].rstrip("\n")
    lower_line = original_line.lower()

    normalized_line = ""

    for letter in lower_line:
        # remove whitespace
        if letter.isspace():
            continue

        # remove punctuation
        if letter in punctuation:
            continue

        normalized_line += letter

    # ignore lines that become empty after normalization
    if normalized_line == "":
        continue

    #store the original line and line number under the normalized version
    if normalized_line in normalized_to_original:
        normalized_to_original[normalized_line].append((i + 1, original_line))
    else:
        normalized_to_original[normalized_line] = [(i + 1, original_line)]

#find sets that have 2 or more lines
near_duplicate_sets = []

for key in normalized_to_original:
    if len(normalized_to_original[key]) >= 2:
        near_duplicate_sets.append(normalized_to_original[key])

#print number of such sets
print("Number of near-duplicate sets:", len(near_duplicate_sets))

#print the first two sets
for set_index in range(min(2, len(near_duplicate_sets))):
    print("\nSet", set_index + 1)
    for line_num, line_text in near_duplicate_sets[set_index]:
        print(str(line_num) + ":", line_text)