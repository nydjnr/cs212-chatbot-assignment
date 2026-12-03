# Feature 1: Rule responder: plan

## Files
- `src/responder.py`: the rule table and `find_reply(message)`.
- `src/main.py`: the input loop (provided by the agent).
- `tests/test_responder.py`: checks from `validation.md`.

## Data structure (student confirms this choice)
A **list of (pattern, template) tuples**.
- A list keeps the order, and order decides which rule wins (requirement 8).
- Each tuple pairs a regular expression with a reply string.
- A template can contain `{0}`, which is filled with the first captured group
  (for the name rule).
- Patterns are written once in lowercase-friendly form and matched with `re.IGNORECASE`.

Alternative considered: a dictionary `{pattern: template}`. Dictionaries keep insertion
order in Python 3.7+, but a list of tuples makes the order obvious when reading the code.

## Steps for `find_reply`
1. Remove spaces from both ends of the message. If nothing is left, return the empty-input reply.
2. Go through the rules in order. For each, try `re.search(pattern, message, re.IGNORECASE)`.
3. On the first match, return the template filled with the captured groups.
4. If no rule matched, return the fallback reply.

## Main loop
Read a line, call `find_reply`, print `bot: ...`, stop when the cleaned, lowercased line is `bye`.
Also stop cleanly on end of input (Ctrl-D) so it never crashes.

## Shared constants
`EMPTY_REPLY` and `FALLBACK_REPLY` live in `src/replies.py` so the session can tell when no rule matched.
