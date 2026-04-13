import nltk
from nltk.tokenize import word_tokenize

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')  # IMPORTANT FIX

# Input text
text = "The quick brown fox jumps over the lazy dog"

# Tokenize
tokens = word_tokenize(text)

# POS Tagging
pos_tags = nltk.pos_tag(tokens)

# Output
print("Tokens:", tokens)
print("POS Tags:", pos_tags)
