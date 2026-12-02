from collections import defaultdict
import random

def generate_markov_text(sentences, n=2, max_words=30):
    n = max(1, min(5, n))

    transitions = defaultdict(list)
    starts = []

    for sentence in sentences:
        words = ["<START>"] * n + sentence.split() + ["<END>"]

        starts.append(tuple(words[:n]))

        for i in range(len(words) - n):
            state = tuple(words[i:i+n])
            next_word = words[i+n]
            transitions[state].append(next_word)

    current_state = random.choice(starts)
    output = []

    while len(output) < max_words:
        possible_next_words = transitions.get(current_state)

        if not possible_next_words:
            break

        next_word = random.choice(possible_next_words)

        if next_word == "<END>":
            break

        output.append(next_word)
        current_state = tuple((list(current_state) + [next_word])[-n:])

    return " ".join(output)
 
 
# Load corpus from a text file
with open("eng_news_2016_10K-sentences.txt", "r", encoding="utf-8") as file:
    corpus = [
        line.strip()
        for line in file
        if line.strip()
    ]

# Generate text
print("BREAKING NEWS:", generate_markov_text(corpus, n=5))