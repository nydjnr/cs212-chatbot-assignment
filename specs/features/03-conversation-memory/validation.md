# Feature 3: validation

Run `python3 -m unittest tests.test_session`.

| Check | Expected |
|---|---|
| `respond("hello")` | transcript is `[("user","hello"),("bot","Hello! How can I help?")]` |
| `what is my name` before and after `my name is Ada` | not told yet; then `Your name is Ada.` |
| `save` then read the file | lines `user: hello` and `bot: Hello! How can I help?` |
| `save` then `load` into a new session | same turns |
| line `user: note: a: b` | loads as `("user", "note: a: b")` |
| `save_history(folder)` | file named like `session-2026-12-01-1430.txt` |

By hand: chat, type `bye`, open the file in `history/`.
