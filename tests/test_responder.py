import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from responder import find_reply

FALLBACK = "I am not sure how to answer that. Can you say it another way?"
EMPTY = "Say something and I will reply."


class TestRuleResponder(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(find_reply("hello"), "Hello! How can I help?")

    def test_ignores_case(self):
        self.assertEqual(find_reply("HELLO"), "Hello! How can I help?")

    def test_name_capture(self):
        self.assertEqual(find_reply("my name is Ada"), "Nice to meet you, Ada.")

    def test_bot_name(self):
        self.assertEqual(find_reply("what is your name"), "I am ChatBot.")

    def test_about_bot(self):
        self.assertEqual(find_reply("who are you"), "I am a small chat bot built in Python.")

    def test_how_are_you(self):
        self.assertEqual(find_reply("how are you"), "I am doing well, thanks for asking.")

    def test_thanks(self):
        self.assertEqual(find_reply("thanks a lot"), "You are welcome.")

    def test_help(self):
        self.assertEqual(find_reply("help"),
                         "Try saying hello, telling me your name, or asking who I am.")

    def test_weather(self):
        self.assertEqual(find_reply("how is the weather"),
                         "I cannot check the weather, but I hope it is nice.")

    def test_farewell(self):
        self.assertEqual(find_reply("bye"), "Goodbye! Talk soon.")
        self.assertEqual(find_reply("see you"), "Goodbye! Talk soon.")

    def test_no_partial_word_match(self):
        self.assertEqual(find_reply("this is a test"), FALLBACK)

    def test_fallback(self):
        self.assertEqual(find_reply("asdfgh"), FALLBACK)

    def test_empty(self):
        self.assertEqual(find_reply(""), EMPTY)
        self.assertEqual(find_reply("   "), EMPTY)

    def test_first_rule_wins(self):
        self.assertEqual(find_reply("hello my name is Ada"), "Nice to meet you, Ada.")


if __name__ == "__main__":
    unittest.main()
