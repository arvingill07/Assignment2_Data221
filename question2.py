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

#construct bigrams and count frequency
bigram_freq = {}

for i in range(len(criteria_fulfilled_tokens) - 1):
    bigram = criteria_fulfilled_tokens[i] + " " + criteria_fulfilled_tokens[i + 1]

    if bigram in bigram_freq:
        bigram_freq[bigram] += 1
    else:
        bigram_freq[bigram] = 1

#sort and print top 5
items = list(bigram_freq.items())
items.sort(key=lambda x: x[1], reverse=True)

for bigram, count in items[:5]:
    print(bigram, "->", count)