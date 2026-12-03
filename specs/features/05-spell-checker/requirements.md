# Feature 5: Spell checker: requirements

1. The app loads `data/words.txt` (one word per line).
2. For every word in the user's message that is not in the list, the reply gets an extra line
   with the closest known word: `(Did you mean 'hello' instead of 'helo'?)`.
3. If nothing is close enough, the line says `(I do not know the word 'xyz'.)`.
4. Known-word lookups use a set. Words with apostrophes are skipped. Messages like `my name is Ada` are not checked.
