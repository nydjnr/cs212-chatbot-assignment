# Feature 2: validation

Run `python3 -m unittest tests.test_markov`.

| Check | Expected |
|---|---|
| `count_words("the cat sat on the mat the cat ran".split())` | `the` is 3, `cat` is 2, `mat` is 1 |
| bigram map of that text | `("the","cat")` maps to `["sat","ran"]`; 6 keys |
| same seed twice | identical reply |
| message `the market` | reply starts with `the market` |
| reply length | at most 15 words |
| text `x y z w`, message `x y` | `x y z w` (stops at the dead end) |

By hand: start the app and read the key counts it prints. Check that the bigram map has hundreds of keys.
