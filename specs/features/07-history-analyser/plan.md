# Feature 7: plan

- Read the file line by line. Keep lines that start with `user: ` and cut that prefix off.
- Lowercase, split on spaces, strip punctuation from the ends (same cleaning as the Markov loader).
- Count with a dictionary (`counts.get(word, 0) + 1`), skipping stopwords (a set).
- Sort the `(word, count)` pairs with a key that gives `(-count, word)`: biggest count first, then A to Z. Keep the first 10.
- Why it works: the `speaker: text` format puts the speaker at the start of the line, so a `startswith` test is enough.
  Change to make it easier: none needed. Harder case: a message containing a newline would break one-turn-per-line.
