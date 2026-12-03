# Extension 1: validation

Run `python3 -m unittest tests.test_session` (the last five tests cover the commands).

| Input | Expected |
|---|---|
| `/help` | help text; transcript still empty |
| `hello` then `/history` | contains `user: hello` |
| `/reset` then `/history` | `Conversation cleared.` then `No conversation yet.` |
| `/order 3`, `/order 9` | `Markov order set to 3.`, then the usage line |
| `/nope` | `Unknown command. Type /help.` |
