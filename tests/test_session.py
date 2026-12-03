import os
import re
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from session import ChatSession


class TestSession(unittest.TestCase):
    def test_transcript_records_both_sides(self):
        s = ChatSession()
        s.respond("hello")
        self.assertEqual(s.turns, [("user", "hello"), ("bot", "Hello! How can I help?")])

    def test_remembers_name(self):
        s = ChatSession()
        self.assertEqual(s.respond("what is my name"), "You have not told me your name yet.")
        s.respond("my name is Ada")
        self.assertEqual(s.respond("what is my name"), "Your name is Ada.")

    def test_save_format_one_turn_per_line(self):
        s = ChatSession()
        s.respond("hello")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "t.txt")
            s.save(path)
            with open(path) as f:
                lines = f.read().splitlines()
        self.assertEqual(lines, ["user: hello", "bot: Hello! How can I help?"])

    def test_save_then_load_round_trip(self):
        s = ChatSession()
        s.respond("hello")
        s.respond("thanks")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "t.txt")
            s.save(path)
            other = ChatSession()
            other.load(path)
        self.assertEqual(other.turns, s.turns)

    def test_load_keeps_colons_in_text(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "t.txt")
            with open(path, "w") as f:
                f.write("user: note: a: b\n\nbot: ok\n")
            s = ChatSession()
            s.load(path)
        self.assertEqual(s.turns, [("user", "note: a: b"), ("bot", "ok")])

    def test_save_history_uses_timestamped_name(self):
        s = ChatSession()
        s.respond("hello")
        with tempfile.TemporaryDirectory() as d:
            path = s.save_history(d)
            self.assertTrue(os.path.exists(path))
            self.assertRegex(os.path.basename(path), r"^session-\d{4}-\d{2}-\d{2}-\d{4}\.txt$")

    # extension: command menu
    def test_commands_are_not_in_transcript(self):
        s = ChatSession()
        self.assertIn("/history", s.respond("/help"))
        self.assertEqual(s.turns, [])

    def test_history_and_reset(self):
        s = ChatSession()
        s.respond("hello")
        self.assertIn("user: hello", s.respond("/history"))
        self.assertEqual(s.respond("/reset"), "Conversation cleared.")
        self.assertEqual(s.turns, [])
        self.assertEqual(s.respond("/history"), "No conversation yet.")

    def test_order_command(self):
        s = ChatSession()
        self.assertEqual(s.respond("/order 3"), "Markov order set to 3.")
        self.assertEqual(s.order, 3)
        self.assertEqual(s.respond("/order 9"), "Usage: /order 2  or  /order 3")

    def test_unknown_command(self):
        self.assertEqual(ChatSession().respond("/nope"), "Unknown command. Type /help.")


if __name__ == "__main__":
    unittest.main()
