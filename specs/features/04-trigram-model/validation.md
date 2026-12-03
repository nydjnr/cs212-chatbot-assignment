# Feature 4: validation

| Check | Expected |
|---|---|
| trigram map of `the cat sat on the mat the cat ran` | `("the","cat","sat")` maps to `["on"]`; 6 keys |
| text `a b c d b c`, order 3, start `a b`, length 8 | `a b c d b c d b` (falls back to a bigram at `d b c`) |
| start-up | prints `Bigram model: N keys` and `Trigram model: M keys` |
| `/order 3` then a message with no rule | still replies |
