# Extension 1: Command menu: requirements

Input that starts with `/` is a command, handled before the rule responder.

| Command | Result |
|---|---|
| `/help` | list of commands |
| `/history` | the conversation so far (`No conversation yet.` if empty) |
| `/reset` | clears the transcript and the remembered name: `Conversation cleared.` |
| `/order 2` or `/order 3` | switches the Markov model: `Markov order set to N.` |
| anything else | `Unknown command. Type /help.` |

Commands are **not** added to the transcript, so they never appear in saved history or in feature 7's counts.
