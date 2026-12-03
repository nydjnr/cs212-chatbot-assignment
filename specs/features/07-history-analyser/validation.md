# Feature 7: validation

Run `python3 -m unittest tests.test_analyser`.

| Input file | Expected |
|---|---|
| `user: Hello hello World!`, `bot: ignore me me me`, `user: the world` | words `hello hello world the world` (no bot words) |
| top 2 of those words | `[("hello",2),("world",2)]` |
| `the the the cat` with `the` as a stopword | `[("cat",1)]` |

By hand: chat, type `bye`, run `python3 src/analyser.py`, choose `1`, answer `y`.
