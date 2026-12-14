import random

filepath = r"C:\Users\artem\OneDrive\Desktop\бебебеб.txt"
target_len = 100

f = open(filepath, "r", encoding="utf-8")
text = f.read()
f.close()

words = text.split()
chain = {}

for i in range(len(words) - 1):
    w1 = words[i]
    w2 = words[i + 1]

    if w1 not in chain:
        chain[w1] = []
    chain[w1].append(w2)

starts = []
for w in chain:
    if len(w) > 0 and w[0].isupper():
        starts.append(w)

current_word = random.choice(starts)
result = [current_word]

while len(result) < target_len:
    if current_word not in chain:
        current_word = random.choice(starts)
        result.append(current_word)
        continue

    next_words = chain[current_word]
    next_word = random.choice(next_words)
    result.append(next_word)
    current_word = next_word

print(" ".join(result))