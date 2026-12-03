import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import config
import markov

WORDS = "the cat sat on the mat the cat ran".split()
LOOP = "a b c d b c".split()


class TestMarkov(unittest.TestCase):
    def test_default_reply_length_is_15(self):
        self.assertEqual(config.REPLY_LENGTH, 15)

    def test_clean_words(self):
        self.assertEqual(markov.clean_words("Hello, World! (It's...)"),
                         ["hello", "world", "it's"])

    def test_count_words(self):
        counts = markov.count_words(WORDS)
        self.assertEqual(counts["the"], 3)
        self.assertEqual(counts["cat"], 2)
        self.assertEqual(counts["mat"], 1)

    def test_bigram_map(self):
        succ = markov.build_successors(WORDS, 2)
        self.assertEqual(succ[("the", "cat")], ["sat", "ran"])
        self.assertEqual(succ[("cat", "sat")], ["on"])
        self.assertNotIn(("cat", "ran"), succ)      # last pair has no next word
        self.assertEqual(len(succ), 6)

    def test_keys_are_tuples(self):
        for key in markov.build_successors(WORDS, 2):
            self.assertIsInstance(key, tuple)

    def test_default_order_is_two(self):
        self.assertEqual(markov.build_successors(WORDS), markov.build_successors(WORDS, 2))

    def test_trigram_map(self):
        succ = markov.build_successors(WORDS, 3)
        self.assertEqual(succ[("the", "cat", "sat")], ["on"])
        self.assertEqual(len(succ), 6)

    def test_same_seed_same_reply(self):
        words = markov.load_words(config.TRAINING_FILE)
        models = {2: markov.build_successors(words, 2), 3: markov.build_successors(words, 3)}
        one = markov.generate(models, 2, "hello there", seed=7)
        two = markov.generate(models, 2, "hello there", seed=7)
        self.assertEqual(one, two)
        self.assertLessEqual(len(one.split()), config.REPLY_LENGTH)
        self.assertGreater(len(one.split()), 2)

    def test_starts_from_bigram_in_message(self):
        words = markov.load_words(config.TRAINING_FILE)
        models = {2: markov.build_successors(words, 2), 3: markov.build_successors(words, 3)}
        reply = markov.generate(models, 2, "the market", seed=1)
        self.assertTrue(reply.startswith("the market"))

    def test_trigram_falls_back_to_bigram(self):
        models = {2: markov.build_successors(LOOP, 2), 3: markov.build_successors(LOOP, 3)}
        # trigram (d, b, c) is the last window, so it has no successors: use bigram (b, c)
        reply = markov.generate(models, 3, "a b", length=8)
        self.assertEqual(reply, "a b c d b c d b")

    def test_stops_early_at_dead_end(self):
        models = {2: markov.build_successors("x y z w".split(), 2), 3: {}}
        reply = markov.generate(models, 2, "x y", length=15)
        self.assertEqual(reply, "x y z w")     # key (z, w) has no successors: stop


if __name__ == "__main__":
    unittest.main()
