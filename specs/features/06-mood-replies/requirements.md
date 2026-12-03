# Feature 6: Mood-based reply selection: requirements

1. The app has a positive word list and a negative word list (dictionary keys).
2. Score of a message = number of positive words minus number of negative words.
3. Score above 0 gives an upbeat reply, below 0 a calm and supportive reply, exactly 0 a neutral reply.
   Each tone has its own pool of replies, kept in a dictionary.
4. A message with words from both lists is scored by the difference. Equal counts cancel out to 0 (neutral).
5. No word may be in both lists (the program refuses to start if one is).
6. Mood replies are used when no rule matches.
