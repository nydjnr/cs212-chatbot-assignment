# Feature 2: Markov text generator: requirements

1. The app loads a training text from `data/training.txt`.
2. It splits the text into words, lowercases them and strips punctuation from the ends of each word.
3. It builds a **successor map**: each key is a tuple of two consecutive words (a bigram);
   each value is the list of words that followed that pair. A word that follows twice is listed twice.
4. A reply has a fixed number of words, set by one named constant (`REPLY_LENGTH`, default 15).
   It stops early only when it reaches a key with no successors.
5. It starts from a bigram that appears in the user's message when one exists; otherwise from a random bigram.
6. It accepts a random seed, so a test gets the same output every time.
7. The training text is public domain or original, and is recorded in `data/SOURCES.md`.

## Where it fits
When no rule matches (feature 1) the session adds a Markov sentence to the reply (see feature 6 plan).
