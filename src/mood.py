"""Feature 6: mood-based reply selection."""
import re

POSITIVE = dict.fromkeys([
    "good", "great", "happy", "love", "like", "nice", "wonderful", "excellent",
    "awesome", "glad", "fun", "enjoy", "beautiful", "amazing", "fantastic",
    "excited", "cool", "perfect", "best", "pleased",
], 1)

NEGATIVE = dict.fromkeys([
    "bad", "sad", "angry", "hate", "terrible", "awful", "horrible", "tired",
    "upset", "worried", "lonely", "hurt", "boring", "worst", "annoyed",
    "scared", "stressed", "unhappy", "afraid", "miserable",
], 1)

REPLY_POOLS = {
    "upbeat": [
        "That is great to hear!",
        "Wonderful, I am glad things are going well.",
        "That sounds like a good day.",
    ],
    "supportive": [
        "I am sorry to hear that. Take your time.",
        "That sounds hard. I am here to listen.",
        "It is okay to feel that way. Things can get better.",
    ],
    "neutral": [
        "I see.",
        "Tell me more.",
        "Interesting, go on.",
    ],
}


def check_lists():
    """A word in both lists would cancel itself out, so refuse to start with one."""
    for word in POSITIVE:
        if word in NEGATIVE:
            raise ValueError("word in both lists: " + word)


check_lists()


def score(message):
    """Number of positive words minus number of negative words."""
    total = 0
    for word in re.findall(r"[a-z']+", message.lower()):
        if word in POSITIVE:
            total += 1
        if word in NEGATIVE:
            total -= 1
    return total


def tone_for(value):
    if value > 0:
        return "upbeat"
    if value < 0:
        return "supportive"
    return "neutral"


def pick_reply(message, rng):
    """Choose a reply from the pool that matches the message's mood."""
    tone = tone_for(score(message))
    return rng.choice(REPLY_POOLS[tone])
