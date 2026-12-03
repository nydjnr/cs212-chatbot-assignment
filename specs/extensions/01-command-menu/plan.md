# Extension 1: plan

- `ChatSession.respond` checks `message.strip().startswith("/")` first and returns `handle_command(...)`
  before any turn is recorded.
- `handle_command` splits the text into parts; `parts[0]` is the command, an `if` chain picks the action.
- `/order` accepts only `"2"` or `"3"`, so a typo cannot break the generator.
- No new libraries.
