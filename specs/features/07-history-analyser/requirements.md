# Feature 7: History analyser: requirements

1. `python3 src/analyser.py` lists the files in `history/` with numbers; the user picks a number or a file name.
2. It counts the words in the **user's** turns only (lines starting `user: `).
3. It can ignore the common words in `data/stopwords.txt` (the user answers y/n).
4. It prints the ten most common words with their counts. Ties are listed alphabetically.
