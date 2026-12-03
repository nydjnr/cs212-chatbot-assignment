# Feature 2: Markov text generator: plan

## Files
`src/markov.py` (all), `src/config.py` (`REPLY_LENGTH`, file paths), `tests/test_markov.py`.

## Data structures and why
- **Word list** (list of strings): the text in order, so we can look at consecutive words.
- **Counts** (dictionary word -> int): `count_words`, used to report vocabulary size at start-up.
- **Successor map** (dictionary tuple -> list): `build_successors`.
  - Key is a *tuple* because dictionary keys must be immutable (a list cannot be a key).
  - Value is a *list* because we append to it, and repeats keep the real frequencies.

## Generation steps
1. Choose a start bigram (`find_start`).
2. Repeat: look up the last two words, pick one successor with `random.Random(seed).choice`, append it.
3. Stop at `REPLY_LENGTH` words or when the key is missing.

## Limits
Replies are locally plausible and globally meaningless: the model only remembers two words.
