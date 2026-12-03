"""Settings in one place."""
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
HISTORY_DIR = os.path.join(BASE_DIR, "history")

TRAINING_FILE = os.path.join(DATA_DIR, "training.txt")
WORDS_FILE = os.path.join(DATA_DIR, "words.txt")
STOPWORDS_FILE = os.path.join(DATA_DIR, "stopwords.txt")

REPLY_LENGTH = 15   # words in a Markov reply (feature 2)
MARKOV_ORDER = 2    # 2 = bigram keys, 3 = trigram keys (feature 4)
