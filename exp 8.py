import nltk
from collections import defaultdict, Counter

# Download required data
nltk.download('treebank')

# Load training data
train_data = nltk.corpus.treebank.tagged_sents()

# Build frequency model
word_tag_freq = defaultdict(Counter)

for sentence in train_data:
    for word, tag in sentence:
        word_tag_freq[word.lower()][tag] += 1

# Tagging function
def stochastic_tagger(sentence):
    result = []
    for word in sentence.split():
        word_lower = word.lower()
        
        if word_lower in word_tag_freq:
            tag = word_tag_freq[word_lower].most_common(1)[0][0]
        else:
            tag = "NN"  # default
        
        result.append((word, tag))
    
    return result

# Test
sentence = "The dog runs fast"
print("Tagged Sentence:", stochastic_tagger(sentence))
