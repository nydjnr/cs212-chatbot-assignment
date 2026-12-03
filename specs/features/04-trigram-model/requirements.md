# Feature 4: Trigram model: requirements

1. The generator can use keys of three consecutive words instead of two.
2. A setting (`MARKOV_ORDER` in `config.py`, or `/order 2|3` while chatting) chooses bigram or trigram. Both produce replies.
3. If a trigram key has no successors, the generator uses the bigram key for that step.
4. At start-up the app prints the number of keys in each model.
