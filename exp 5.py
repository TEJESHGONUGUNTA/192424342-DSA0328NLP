from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["running", "jumps", "easily", "fairly", "studies"]

print("Original Words:", words)

stemmed = [stemmer.stem(word) for word in words]

print("Stemmed Words:", stemmed)
