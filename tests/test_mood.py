import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import mood


class TestMood(unittest.TestCase):
    def test_positive_score(self):
        self.assertEqual(mood.score("I love this good day"), 2)

    def test_negative_score(self):
        self.assertEqual(mood.score("I am sad"), -1)

    def test_neutral_score(self):
        self.assertEqual(mood.score("the table is wooden"), 0)

    def test_mixed_message_cancels_out(self):
        self.assertEqual(mood.score("the food was good but the rain was bad"), 0)
        self.assertEqual(mood.tone_for(0), "neutral")

    def test_more_positive_than_negative(self):
        self.assertEqual(mood.tone_for(mood.score("good good bad")), "upbeat")

    def test_no_word_in_both_lists(self):
        for word in mood.POSITIVE:
            self.assertNotIn(word, mood.NEGATIVE)

    def test_reply_comes_from_the_right_pool(self):
        rng = random.Random(3)
        self.assertIn(mood.pick_reply("I am so happy", rng), mood.REPLY_POOLS["upbeat"])
        self.assertIn(mood.pick_reply("I am so sad", rng), mood.REPLY_POOLS["supportive"])
        self.assertIn(mood.pick_reply("table", rng), mood.REPLY_POOLS["neutral"])


if __name__ == "__main__":
    unittest.main()
