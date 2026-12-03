# Feature 1: Rule responder: validation

Run `python3 -m unittest discover tests`; all tests must pass. Then try these by hand:

| Input | Expected reply |
|---|---|
| `hello` | `Hello! How can I help?` |
| `HELLO` | `Hello! How can I help?` |
| `my name is Ada` | `Nice to meet you, Ada.` |
| `what is your name` | `I am ChatBot.` |
| `who are you` | `I am a small chat bot built in Python.` |
| `thanks a lot` | `You are welcome.` |
| `this is a test` | fallback (the "hi" inside "this" must NOT trigger the greeting) |
| `asdfgh` | `I am not sure how to answer that. Can you say it another way?` |
| `` (empty) | `Say something and I will reply.` |
| `   ` (spaces) | `Say something and I will reply.` |
| `hello my name is Ada` | `Nice to meet you, Ada.` (name rule is listed before the greeting) |
| `bye` | `Goodbye! Talk soon.` and the app stops |

## Order check (answers the Why question)
`hello my name is Ada` matches both the greeting and the name rule. Swap the two rules in
the table and run it again: the reply changes. Write down what you see.
