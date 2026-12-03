# Feature 4: plan

- `build_successors(words, order)` (written in feature 2) already takes the key length, so the same
  function builds both maps. Both are stored in `models = {2: ..., 3: ...}`.
- `generate(models, order, ...)`: with order 3 and at least 3 words so far, try the trigram key
  `tuple(out[-3:])`; if it is missing, try the bigram key `tuple(out[-2:])`; if that is missing, stop.
- The first step always uses a bigram, because only two words exist yet.
- Memory: a longer key means more distinct keys, so a bigger dictionary. Gain: replies copy longer
  stretches of the real text, so they make more sense but vary less. Record the key counts the app prints
  for your final text in your own notes (**not measured** until you run it).
