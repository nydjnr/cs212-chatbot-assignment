# Mission

**Purpose.** A small command-line chat app that replies to what the user types.
It is a learning project: it shows how patterns (regular expressions), dictionaries,
lists and tuples, classes and files can be combined into one program.

**Users.** The student who built it, classmates, and the instructor during the viva.

**What it does.** It matches the user's message against rules, can also generate new
sentences with a Markov model trained on a public-domain text, remembers the
conversation, saves it to a file, and analyses saved conversations.

**What it must never do.**
- Crash on unexpected input (empty lines, symbols, very long lines).
- Pretend to be a person, or give medical, legal or financial advice.
- Train on copyrighted text, or use code copied from other students or the internet.
- Send any data over the network. Everything stays on the user's computer.
