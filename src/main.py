# CS 212 Final Project: Chat App
# Student: Nana Yaw Danquah
# Help received: Claude (Anthropic) helped write the specs, code and tests. OpenAI Codex
#   (GPT-6) reviewed the final package and updated its handoff documentation.
# Tools used: Claude (Anthropic), OpenAI Codex desktop (GPT-6)
# Extension: command menu (/help, /history, /reset, /order)

import config
import markov
import spellcheck
from session import ChatSession


def build_session():
    words = markov.load_words(config.TRAINING_FILE)
    counts = markov.count_words(words)
    models = {2: markov.build_successors(words, 2),
              3: markov.build_successors(words, 3)}
    print("Training text:", len(words), "words,", len(counts), "different words")
    print("Bigram model:", len(models[2]), "keys")
    print("Trigram model:", len(models[3]), "keys")
    known = spellcheck.load_word_list(config.WORDS_FILE)
    return ChatSession(models, known)


def main():
    session = build_session()
    print("Chat app. Type 'bye' to quit, /help for commands.")
    while True:
        try:
            line = input("you: ")
        except EOFError:
            break
        print("bot:", session.respond(line))
        if line.strip().lower() == "bye":
            break
    path = session.save_history()
    print("Conversation saved to", path)


if __name__ == "__main__":
    main()
