

def filter_long_words(words, min_length):
    """
    Return list of words longer than min_length.
    """
    return [w for w in words if len(w) > min_length]


words = ["cat", "elephant", "dog", "butterfly"]
print(filter_long_words(words, 5))
