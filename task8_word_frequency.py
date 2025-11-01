def count_word_frequency(words):
    """
    Count frequency of each word in the list.
    Returns: dictionary with word as key and count as value
    """
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq


words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
print(count_word_frequency(words))
