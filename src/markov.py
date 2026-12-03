"""Features 2 and 4: Markov text generator (bigram or trigram keys).
"""
import random
import string

import config

PUNCTUATION = string.punctuation + "\u201c\u201d\u2018\u2019\u2014"


def clean_words(text):
    """Split text into lowercase words with punctuation removed from the ends."""
    words = []
    for token in text.lower().split():
        word = token.strip(PUNCTUATION)
        if word != "":
            words.append(word)
    return words


def load_words(path):
    """Read a text file and return its list of cleaned words."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return clean_words(text)


def count_words(words):
    """Return a dictionary: word -> how many times it appears."""
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def build_successors(words, order=2):
    """Return the successor map for keys of `order` consecutive words.

    Each key is a tuple of `order` words. Each value is the list of words that
    came right after that key in the text. A word that follows the key twice
    is in the list twice, so random.choice picks it twice as often.
    """
    successors = {}
    for i in range(len(words) - order):
        key = tuple(words[i:i + order])
        next_word = words[i + order]
        if key not in successors:
            successors[key] = []
        successors[key].append(next_word)
    return successors


def find_start(successors, message_words, rng):
    """Pick a starting bigram: one from the user's message if possible."""
    matches = []
    for i in range(len(message_words) - 1):
        key = (message_words[i], message_words[i + 1])
        if key in successors:
            matches.append(key)
    if len(matches) > 0:
        return rng.choice(matches)
    return rng.choice(list(successors))


def generate(models, order, message, seed=None, length=None):
    """Generate a reply of `length` words.

    models: dictionary {2: bigram successor map, 3: trigram successor map}
    order:  2 or 3. With 3, a missing trigram key falls back to the bigram key.
    seed:   makes the output repeatable (used by tests).
    Stops early only when the current key has no successors.
    """
    if length is None:
        length = config.REPLY_LENGTH
    rng = random.Random(seed)
    bigrams = models[2]
    if len(bigrams) == 0:
        return ""
    start = find_start(bigrams, clean_words(message), rng)
    out = list(start)
    while len(out) < length:
        options = None
        if order == 3 and len(out) >= 3:
            options = models[3].get(tuple(out[-3:]))
        if not options:
            options = bigrams.get(tuple(out[-2:]))
        if not options:
            break
        out.append(rng.choice(options))
    return " ".join(out)
