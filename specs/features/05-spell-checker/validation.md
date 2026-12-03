# Feature 5: validation

Known set `{hello, world, help}`.

| Input | Expected |
|---|---|
| `load_word_list` on a file `Hello`, `world`, blank line, `  Help ` | `{"hello","world","help"}` |
| `is_known("HELLO")` / `is_known("helo")` | True / False |
| `suggest("helo")` | `hello` |
| `suggest("zzzzzz")` | None |
| `check_message("helo world")` | one hint, mentioning `helo` and `hello` |
| In the app: `helo there` | rule or Markov reply, then `(Did you mean 'hello' instead of 'helo'?)` |
