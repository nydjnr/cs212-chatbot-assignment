"""Feature 1: rule responder.

The rule table is a list of (pattern, template) tuples.
- pattern: a regular expression
- template: the reply; {0} is replaced by the first captured group
The list is checked from top to bottom and the FIRST rule that matches wins,
so more specific rules go above more general ones.
"""
import re

from replies import EMPTY_REPLY, FALLBACK_REPLY

RULES = [
    (r"my name is (\w+)", "Nice to meet you, {0}."),
    (r"\bwhat is your name\b", "I am ChatBot."),
    (r"\b(who|what) are you\b", "I am a small chat bot built in Python."),
    (r"\bhow are you\b", "I am doing well, thanks for asking."),
    (r"\b(hello|hi|hey)\b", "Hello! How can I help?"),
    (r"\b(thanks|thank you)\b", "You are welcome."),
    (r"\bhelp\b", "Try saying hello, telling me your name, or asking who I am."),
    (r"\bweather\b", "I cannot check the weather, but I hope it is nice."),
    (r"\b(bye|goodbye|see you)\b", "Goodbye! Talk soon."),
]


def find_reply(message):
    """Return the reply for one message (a string)."""
    message = message.strip()
    if message == "":
        return EMPTY_REPLY
    for pattern, template in RULES:
        match = re.search(pattern, message, re.IGNORECASE)
        if match:
            return template.format(*match.groups())
    # Only after every rule has been tried and none matched.
    return FALLBACK_REPLY
