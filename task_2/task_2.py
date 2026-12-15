import os
import random

base_dir = os.path.dirname(os.path.abspath(__file__))
filepath = os.path.join(base_dir, "бебебеб.txt")
target_len = 1000
order = 1


def load_text(path):
    f = open(path, "r", encoding="utf-8")
    text = f.read()
    f.close()
    return text


def split_words(text):
    return text.split()


def build_chain(words, order=1):
    chain = {}
    for i in range(len(words) - order):
        key = tuple(words[i : i + order])
        next_word = words[i + order]
        if key not in chain:
            chain[key] = []
        chain[key].append(next_word)
    return chain


def get_start_states(chain):
    starts = []
    for key in chain:
        first_word = key[0]
        if len(first_word) > 0 and first_word[0].isupper():
            starts.append(key)
    if len(starts) == 0:
        return list(chain.keys())
    return starts


def generate_text(chain, target_len, order=1, seed=None):
    if len(chain) == 0 or target_len <= 0:
        return ""

    if seed is not None:
        random.seed(seed)

    starts = get_start_states(chain)
    current = random.choice(starts)
    result = list(current)

    while len(result) < target_len:
        if current not in chain:
            current = random.choice(starts)
            result.extend(current)
            continue

        next_word = random.choice(chain[current])
        result.append(next_word)
        if order == 1:
            current = (next_word,)
        else:
            current = current[1:] + (next_word,)

    return " ".join(result[:target_len])


def main():
    text = load_text(filepath)
    words = split_words(text)
    chain = build_chain(words, order)
    result = generate_text(chain, target_len, order)
    print(result)


if __name__ == "__main__":
    main()