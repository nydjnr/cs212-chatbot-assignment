# Feature 6: validation

Run `python3 -m unittest tests.test_mood`.

| Message | Score | Tone |
|---|---|---|
| `I love this good day` | 2 | upbeat |
| `I am sad` | -1 | supportive |
| `the table is wooden` | 0 | neutral |
| `the food was good but the rain was bad` (both lists) | 0 | neutral |
| `good good bad` | 1 | upbeat |

Also: no word appears in both lists, and every reply comes from the pool for its tone.
