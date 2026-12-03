"""Feature 5: spell checker.

Closeness uses difflib (see specs/features/05-spell-checker/plan.md).
"""
import difflib
import re


def load_word_list(path):
    """Read a word list (one word per line) and return a set of lowercase words."""
    words = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            word = line.strip().lower()
            if word != "":
                words.add(word)
    return words


def is_known(word, known):
    """Return True if the word is in the set `known` (ignoring upper/lower case)."""
    return word.lower() in known


def suggest(word, known):
    """Return the closest known word, or None if nothing is close enough."""
    word = word.lower()
    candidates = []
    for other in known:
        if abs(len(other) - len(word)) <= 2:
            candidates.append(other)
    matches = difflib.get_close_matches(word, candidates, n=1, cutoff=0.7)
    if len(matches) > 0:
        return matches[0]
    return None


def check_message(message, known):
    """Return a list of hint strings, one for each unknown word in the message."""
    hints = []
    for word in re.findall(r"[a-z]+(?:'[a-z]+)?", message.lower()):
        if "'" in word:
            continue
        if not is_known(word, known):
            better = suggest(word, known)
            if better is None:
                hints.append("(I do not know the word '" + word + "'.)")
            else:
                hints.append("(Did you mean '" + better + "' instead of '" + word + "'?)")
    return hints
