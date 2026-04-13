import nltk
import random
from nltk.util import bigrams

nltk.download('punkt')
nltk.download('punkt_tab')

text = "I love natural language processing and I love machine learning"

# Tokenize
tokens = nltk.word_tokenize(text)

# Create bigrams
bi_grams = list(bigrams(tokens))

# Build model
model = {}
for w1, w2 in bi_grams:
    if w1 not in model:
        model[w1] = []
    model[w1].append(w2)

# Start from a word that has continuation
word = random.choice(list(model.keys()))
generated = [word]

# Generate text
for i in range(10):
    if word in model:
        next_word = random.choice(model[word])
        generated.append(next_word)
        word = next_word
    else:
        break

print("Generated Text:", " ".join(generated))
