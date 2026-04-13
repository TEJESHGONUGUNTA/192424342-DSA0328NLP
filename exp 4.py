def pluralize(noun):
    if noun.endswith('y'):
        return noun[:-1] + 'ies'
    elif noun.endswith(('s', 'sh', 'ch', 'x', 'z')):
        return noun + 'es'
    else:
        return noun + 's'

# Test nouns
words = ["cat", "dog", "bus", "baby", "box"]

for word in words:
    print(word, "->", pluralize(word))
