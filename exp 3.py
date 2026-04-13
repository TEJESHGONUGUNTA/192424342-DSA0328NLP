import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download all required resources safely
nltk.download('punkt')
nltk.download('punkt_tab')   # <-- IMPORTANT FIX
nltk.download('wordnet')

# Input text
text = "The children are playing with better toys"

# Tokenization
tokens = word_tokenize(text)

# Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in tokens]

# Output
print("Original Text:", text)
print("Tokens:", tokens)
print("Lemmatized Words:", lemmatized_words)
