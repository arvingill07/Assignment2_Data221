#read the file
with open("sample-file.txt") as f:
    text = f.read()

#split and lowercase tokens
assignment2_sample_file = text.lower()
assignment2_sample_file = assignment2_sample_file.split()

#remove punctuation from the beginning and end of each token
punctuation = '.,!?;:"/()'

punctuation_removed_tokens = []

for word in assignment2_sample_file:

    # remove punctuation from the beginning
    while len(word) > 0 and word[0] in punctuation:
        word = word[1:]

    # remove punctuation from the end
    while len(word) > 0 and word[-1] in punctuation:
        word = word[:-1]

    punctuation_removed_tokens.append(word)

#fulfill the criteria by finally getting rid of all letters with less than 2 letters
criteria_fulfilled_tokens = []

for word in punctuation_removed_tokens:
    letter_count = 0
    for letter in word:
        if letter.isalpha():
            letter_count += 1

    if letter_count >= 2:
        criteria_fulfilled_tokens.append(word)

#since all criteria is met count frequency
freq = {}

for word in criteria_fulfilled_tokens:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

items = list(freq.items())
items.sort(key=lambda x: x[1], reverse=True)

# print top 10
for word, count in items[:10]:
    print(word, "->", count)


