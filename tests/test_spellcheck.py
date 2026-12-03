import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import spellcheck

KNOWN = {"hello", "world", "help"}


class TestSpellcheck(unittest.TestCase):
    def test_load_word_list_returns_lowercase_set(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "w.txt")
            with open(path, "w") as f:
                f.write("Hello\nworld\n\n  Help \n")
            words = spellcheck.load_word_list(path)
        self.assertIsInstance(words, set)
        self.assertEqual(words, {"hello", "world", "help"})

    def test_is_known(self):
        self.assertTrue(spellcheck.is_known("hello", KNOWN))
        self.assertTrue(spellcheck.is_known("HELLO", KNOWN))
        self.assertFalse(spellcheck.is_known("helo", KNOWN))

    def test_suggest(self):
        self.assertEqual(spellcheck.suggest("helo", KNOWN), "hello")
        self.assertIsNone(spellcheck.suggest("zzzzzz", KNOWN))

    def test_check_message(self):
        hints = spellcheck.check_message("helo world", KNOWN)
        self.assertEqual(len(hints), 1)
        self.assertIn("helo", hints[0])
        self.assertIn("hello", hints[0])

    def test_clean_message_has_no_hints(self):
        self.assertEqual(spellcheck.check_message("Hello, world!", KNOWN), [])

    def test_real_word_list_loads(self):
        import config
        words = spellcheck.load_word_list(config.WORDS_FILE)
        self.assertTrue(spellcheck.is_known("market", words))


if __name__ == "__main__":
    unittest.main()
