# Feature 6: plan

- `POSITIVE` and `NEGATIVE`: dictionaries made with `dict.fromkeys(words, 1)`. Dictionary keys give a fast `in` test
  and no duplicates.
- `REPLY_POOLS = {"upbeat": [...], "supportive": [...], "neutral": [...]}`.
- `score(message)`: lowercase, find words with a regular expression, add 1 for each positive, subtract 1 for each negative.
- `check_lists()` runs at import and raises `ValueError` if a word is in both lists. A word in both would add 1 and
  subtract 1, so it would always cancel and never count.
- **How the two intelligences work together:** rules first (predictable, correct but rigid). When no rule matches,
  the reply starts with a mood reply (a tone check) followed by one Markov sentence (variety, but not meaningful).
  Trade-off: rules never say anything wrong but cannot handle new input; Markov always has something to say but may
  make no sense.
