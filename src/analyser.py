"""Feature 7: history analyser. Run:  python3 src/analyser.py"""
import os
import string

import config

PUNCTUATION = string.punctuation + "\u201c\u201d\u2018\u2019\u2014"


def load_user_words(path):
    """Return every word from the user's turns (lines starting `user: `)."""
    words = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("user: "):
                text = line[len("user: "):]
                for token in text.lower().split():
                    word = token.strip(PUNCTUATION)
                    if word != "":
                        words.append(word)
    return words


def load_stopwords(path):
    stopwords = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            word = line.strip().lower()
            if word != "":
                stopwords.add(word)
    return stopwords


def sort_key(item):
    """Sort by count (biggest first), then alphabetically."""
    word, count = item
    return (-count, word)


def top_words(words, stopwords, n=10):
    """Return the n most common words as a list of (word, count) tuples."""
    counts = {}
    for word in words:
        if word in stopwords:
            continue
        counts[word] = counts.get(word, 0) + 1
    items = sorted(counts.items(), key=sort_key)
    return items[:n]


def list_history_files(history_dir):
    names = []
    if os.path.isdir(history_dir):
        for name in sorted(os.listdir(history_dir)):
            if name.endswith(".txt"):
                names.append(name)
    return names


def choose_file(history_dir):
    names = list_history_files(history_dir)
    if len(names) == 0:
        print("No saved conversations in", history_dir)
        return None
    for i, name in enumerate(names, start=1):
        print(i, name)
    choice = input("Number or file name: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(names):
        return os.path.join(history_dir, names[int(choice) - 1])
    if choice in names:
        return os.path.join(history_dir, choice)
    print("Not found.")
    return None


def main():
    path = choose_file(config.HISTORY_DIR)
    if path is None:
        return
    answer = input("Ignore common words? (y/n): ").strip().lower()
    stopwords = set()
    if answer == "y":
        stopwords = load_stopwords(config.STOPWORDS_FILE)
    words = load_user_words(path)
    print("Your words:", len(words))
    for word, count in top_words(words, stopwords, 10):
        print(count, word)


if __name__ == "__main__":
    main()
