# Chat App (CS 212 Final Project)

A Python command-line chat app with rule-based replies, a bigram and trigram
Markov generator, session memory, spell suggestions, mood-based replies, and
a saved-history analyser. The command-menu extension provides `/help`,
`/history`, `/reset`, and `/order`.

## Run

Requires Python 3.10 or later and uses only the standard library. From this
folder, run:

```text
python src/main.py
```

Type `bye` to end the chat and save the transcript under `history/`. Run the
history analyser with `python src/analyser.py`.

## Before submission

The supplied unit test suite passes all 52 tests. You can rerun it with:

```text
python -m unittest discover tests
```

The offline HTML tutorial (`tutorial.html`) and its print-ready PDF
(`tutorial.pdf`) are included. The source, specifications, and tests are also
included. The feature history script is provided in `make_git_history.sh` for
use when Git is configured locally.

Repository: https://github.com/nydjnr/cs212-chatbot-assignment

Project progress is tracked in `specs/constitution/roadmap.md`.

