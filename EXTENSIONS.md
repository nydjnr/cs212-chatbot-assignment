# Extension: command menu

## What it does
Input starting with `/` is treated as a command: `/help`, `/history`, `/reset` and `/order 2|3`.
Commands are handled before the rule responder and are not saved in the transcript.

## Why I chose it
It gives the user control over the conversation and the Markov setting without restarting the app, and it is a small, testable change: one routing step before the rule responder.

## How I tested it
Four unit tests in `tests/test_session.py` cover commands staying out of the transcript, `/history` and `/reset`, valid and invalid `/order` values, and unknown commands. The full supplied suite passed all 52 tests.

## One result I measured
With the included original training text (642 words, 234 different words), the app printed 498 bigram keys and 610 trigram keys.

## What I learned
I learned that commands should be handled before normal chat replies so they
do not become part of the conversation transcript. I also learned how the
bigram and trigram models use word sequences to choose likely next words.

## What would break or needs work
- `/order` changes the setting for this session only; it is not remembered after `bye`.
- A command with extra spaces or capitals works (`/HELP`), but commands are matched exactly otherwise.
