# Feature 3: Conversation memory and saved history: requirements

1. A `ChatSession` class keeps the transcript: a list of turns, each (speaker, text), speaker `user` or `bot`.
2. Every user message and every bot reply is added to the transcript.
3. After the user says `my name is <Name>`, the session remembers it. `what is my name` replies
   `Your name is <Name>.`; before that it replies `You have not told me your name yet.`
4. `save(path)` writes one turn per line, like `user: hello`. `load(path)` reads such a file back into the session.
5. When the user types `bye`, the session saves to `history/session-YYYY-MM-DD-HHMM.txt`.
