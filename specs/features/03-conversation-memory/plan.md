# Feature 3: plan

## Files
`src/session.py` (class `ChatSession`), `src/main.py` (the loop, saves on `bye`), `tests/test_session.py`.

## Design
- `turns`: a list of tuples `(speaker, text)`. A tuple fits because a turn never changes after it is made.
- `name`: `None` until the user says `my name is ...`, found with a regular expression.
- `respond(message)` adds the user turn, builds the reply, adds the bot turn, returns the reply.
- `save` / `load`: Plain text, one turn per line, `speaker: text`.
  `load` splits each line **once** on `": "` so colons inside the text survive.
- `save_history` builds the timestamped file name with `datetime.now().strftime(...)`.

## Why one turn per line
A `for line in file` loop reads one turn at a time, and feature 7 can pick out the user's lines
by checking `line.startswith("user: ")`.
