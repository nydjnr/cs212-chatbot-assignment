import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import analyser


class TestAnalyser(unittest.TestCase):
    def make_file(self, d):
        path = os.path.join(d, "t.txt")
        with open(path, "w") as f:
            f.write("user: Hello hello World!\nbot: ignore me me me\nuser: the world\n")
        return path

    def test_counts_only_user_turns(self):
        with tempfile.TemporaryDirectory() as d:
            words = analyser.load_user_words(self.make_file(d))
        self.assertEqual(words, ["hello", "hello", "world", "the", "world"])

    def test_top_words(self):
        words = ["hello", "hello", "world", "the", "world"]
        self.assertEqual(analyser.top_words(words, set(), 2), [("hello", 2), ("world", 2)])

    def test_stopwords_are_ignored(self):
        words = ["the", "the", "the", "cat"]
        self.assertEqual(analyser.top_words(words, {"the"}, 10), [("cat", 1)])

    def test_load_stopwords(self):
        import config
        self.assertIn("the", analyser.load_stopwords(config.STOPWORDS_FILE))


if __name__ == "__main__":
    unittest.main()
