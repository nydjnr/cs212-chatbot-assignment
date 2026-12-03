# Feature 1: Rule responder: requirements

The app reads one line at a time and prints a reply. It stops when the user types `bye`.

## Behaviour the user sees
1. The prompt is `you: ` and every reply is printed as `bot: <reply>`.
2. Matching ignores upper and lower case ("HELLO" works like "hello").
3. There are at least eight rules. Replies for this feature:

| Rule | Example input | Reply |
|---|---|---|
| Name capture | `my name is Ada` | `Nice to meet you, Ada.` |
| Bot's name | `what is your name` | `I am ChatBot.` |
| About the bot | `who are you` | `I am a small chat bot built in Python.` |
| How are you | `how are you` | `I am doing well, thanks for asking.` |
| Greeting | `hello`, `hi`, `hey` | `Hello! How can I help?` |
| Thanks | `thanks`, `thank you` | `You are welcome.` |
| Help | `help` | `Try saying hello, telling me your name, or asking who I am.` |
| Weather | `how is the weather` | `I cannot check the weather, but I hope it is nice.` |
| Farewell | `bye`, `goodbye`, `see you` | `Goodbye! Talk soon.` |

4. If no rule matches, the reply is `I am not sure how to answer that. Can you say it another way?`
5. Empty input (or only spaces) gets `Say something and I will reply.`
6. The app never crashes on unexpected input.
7. Typing `bye` prints the farewell reply, then the app stops.
8. If a message matches more than one rule, the rule that comes **first** in the table wins.

## Out of scope for this feature
Saving history, Markov replies, spell checking and mood. Those come later.
