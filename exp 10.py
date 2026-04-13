import nltk

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

# Input
sentence = "The cat is playing with balls"

# Step 1: Initial tagging
tokens = nltk.word_tokenize(sentence)
initial_tags = nltk.pos_tag(tokens)

print("Initial Tags:", initial_tags)

# Step 2: Apply transformation rules
def transform(tags):
    new_tags = []
    
    for i, (word, tag) in enumerate(tags):
        
        # Rule 1: words ending with 'ing' → VBG
        if word.endswith("ing"):
            tag = "VBG"
        
        # Rule 2: if previous word is 'the' → noun
        if i > 0 and tags[i-1][0].lower() == "the":
            tag = "NN"
        
        new_tags.append((word, tag))
    
    return new_tags

final_tags = transform(initial_tags)

print("Final Tags:", final_tags)
