"""Feature 3: conversation memory and saved history, plus the command menu (extension).
"""
import os
import random
import re
from datetime import datetime

import config
import markov
import mood
import spellcheck
from replies import FALLBACK_REPLY
from responder import find_reply

HELP_TEXT = (
    "Commands: /help shows this list, /history shows the conversation so far, "
    "/reset clears it, /order 2 or /order 3 switches the Markov model."
)


class ChatSession:
    def __init__(self, models=None, known_words=None, seed=None):
        self.turns = []          # list of tuples: (speaker, text)
        self.name = None         # remembered once the user says "my name is ..."
        self.models = models     # {2: bigram map, 3: trigram map} or None
        self.known_words = known_words
        self.order = config.MARKOV_ORDER
        self.rng = random.Random(seed)

    # ----- transcript -----
    def add_turn(self, speaker, text):
        self.turns.append((speaker, text))

    def save(self, path):
        """Write the transcript to a text file, one turn per line: `user: hello`."""
        with open(path, "w", encoding="utf-8") as f:
            for speaker, text in self.turns:
                f.write(speaker + ": " + text + "\n")

    def load(self, path):
        """Replace self.turns with the turns read from a file made by save()."""
        turns = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if line == "":
                    continue
                # split ONCE, so a ": " inside the text stays in the text
                speaker, text = line.split(": ", 1)
                turns.append((speaker, text))
        self.turns = turns

    def save_history(self, history_dir=None):
        """Save to history/session-YYYY-MM-DD-HHMM.txt and return the path."""
        if history_dir is None:
            history_dir = config.HISTORY_DIR
        os.makedirs(history_dir, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d-%H%M")
        path = os.path.join(history_dir, "session-" + stamp + ".txt")
        self.save(path)
        return path

    # ----- replying -----
    def respond(self, message):
        """Record the user's message, build a reply, record the reply, return it."""
        if message.strip().startswith("/"):
            return self.handle_command(message)   # commands are not part of the transcript
        self.add_turn("user", message)
        reply = self.make_reply(message)
        self.add_turn("bot", reply)
        return reply

    def make_reply(self, message):
        text = message.strip()
        if text == "":
            return find_reply(text)

        name_match = re.search(r"\bmy name is (\w+)", text, re.IGNORECASE)
        if name_match:
            self.name = name_match.group(1)

        if re.search(r"\bwhat(?:'s| is) my name\b", text, re.IGNORECASE):
            if self.name is None:
                return "You have not told me your name yet."
            return "Your name is " + self.name + "."

        reply = find_reply(text)
        if reply == FALLBACK_REPLY:
            reply = self.fallback_reply(text)

        if self.known_words is not None and not name_match:
            for hint in spellcheck.check_message(text, self.known_words):
                reply = reply + "\n" + hint
        return reply

    def fallback_reply(self, text):
        """No rule matched: pick a reply by mood, then add a Markov sentence."""
        reply = mood.pick_reply(text, self.rng)
        if self.models:
            sentence = markov.generate(self.models, self.order, text,
                                       seed=self.rng.randrange(1000000))
            if sentence != "":
                reply = reply + " " + sentence[0].upper() + sentence[1:] + "."
        return reply

    # ----- command menu (extension) -----
    def handle_command(self, text):
        parts = text.strip().split()
        command = parts[0].lower()
        if command == "/help":
            return HELP_TEXT
        if command == "/history":
            if len(self.turns) == 0:
                return "No conversation yet."
            lines = []
            for speaker, said in self.turns:
                lines.append(speaker + ": " + said)
            return "\n".join(lines)
        if command == "/reset":
            self.turns = []
            self.name = None
            return "Conversation cleared."
        if command == "/order":
            if len(parts) == 2 and parts[1] in ("2", "3"):
                self.order = int(parts[1])
                return "Markov order set to " + parts[1] + "."
            return "Usage: /order 2  or  /order 3"
        return "Unknown command. Type /help."
