def count_vowels(text: str) -> int:
    """
    Count the number of vowels (a, e, i, o, u) in text.
    Case-insensitive.
    """
    vowels = set("aeiou")
    return sum(1 for ch in text.lower() if ch in vowels)


print(count_vowels("Hello World"))
print(count_vowels("Python"))