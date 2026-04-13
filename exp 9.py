import nltk

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')

# Define rules
patterns = [
    (r'.*ing$', 'VBG'),
    (r'.*ed$', 'VBD'),
    (r'.*es$', 'VBZ'),
    (r'.*ould$', 'MD'),
    (r'.*\'s$', 'NN$'),
    (r'.*s$', 'NNS'),
    (r'^-?[0-9]+$', 'CD'),
    (r'.*', 'NN')
]

# Create tagger
regexp_tagger = nltk.RegexpTagger(patterns)

# Input
sentence = "The boys are playing and jumped quickly"

tokens = nltk.word_tokenize(sentence)
tags = regexp_tagger.tag(tokens)

print("Tokens:", tokens)
print("Tags:", tags)
