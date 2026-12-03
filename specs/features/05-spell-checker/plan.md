# Feature 5: plan

- **Distance:** `difflib.get_close_matches` with cutoff 0.7. Chosen because it is in the standard library and
  I can explain it as a similarity score between 0 and 1 (twice the matching letters divided by the total letters).
  Edit distance would be the alternative.
- **Speed:** only compare against words within 2 letters of the same length, so the scan is shorter.
- `load_word_list` and `is_known`: The list becomes a **set** of lowercase words.
- A set is a hash table: the lookup jumps to the word. A list would be scanned one word at a time (linear search, Part 1 of the lab).
- For 100,000 words, a missing word costs about 100,000 comparisons in a list and about 1 lookup in a set.
