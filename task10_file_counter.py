import os


def create_file(filename, text):
    """
    Create a file and write text to it if it doesn't exist.
    Returns True if created, False if the file already exists.
    """
    try:
        with open(filename, "x", encoding="utf-8") as f:
            f.write(text)
        print("Created:", os.path.abspath(filename))
    except FileExistsError:
        print("The file already exists:", os.path.abspath(filename))


def count_words_in_file(filename):
    """
    Count total number of words in a file.
    Handle FileNotFoundError - return 0 if file doesn't exist.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            total = 0
            for line in f:
                total += len(line.split())
            return total
    except FileNotFoundError:
        return 0


create_file("sample.txt", "Hello world from Python")

print(count_words_in_file("sample.txt"))
print(count_words_in_file("missing.txt"))

