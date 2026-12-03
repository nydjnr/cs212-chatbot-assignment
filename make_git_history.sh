#!/bin/sh
# Creates one branch per feature, each merged into main, using YOUR git identity.
# Run once, from inside the chat-app folder:   sh make_git_history.sh
set -e
if [ -d .git ]; then echo "This folder is already a git repo. Stop."; exit 1; fi
git init -q
git branch -M main
git config user.name >/dev/null || { echo "Set your name first: git config --global user.name \"Your Name\""; exit 1; }
git config user.email >/dev/null || { echo "Set your email first: git config --global user.email \"you@example.com\""; exit 1; }

feature() {  # feature <branch> <message> <paths...>
  branch=$1; msg=$2; shift 2
  git checkout -q -b "$branch"
  git add "$@"
  git commit -q -m "$msg"
  git checkout -q main
  git merge -q --no-ff "$branch" -m "Merge $branch"
}

git add README.md .gitignore specs/constitution src/config.py src/replies.py data history/.gitkeep
git commit -q -m "Project scaffold: constitution, config, data"

feature rule-responder      "Feature 1: rule responder"            specs/features/01-rule-responder src/responder.py tests/test_responder.py
feature markov-generator    "Feature 2: Markov text generator"     specs/features/02-markov-generator src/markov.py tests/test_markov.py
feature conversation-memory "Feature 3: conversation memory"       specs/features/03-conversation-memory src/session.py tests/test_session.py
feature trigram-model       "Feature 4: trigram model"             specs/features/04-trigram-model
feature spell-checker       "Feature 5: spell checker"             specs/features/05-spell-checker src/spellcheck.py tests/test_spellcheck.py
feature mood-replies        "Feature 6: mood-based replies"        specs/features/06-mood-replies src/mood.py tests/test_mood.py
feature history-analyser    "Feature 7: history analyser"          specs/features/07-history-analyser src/analyser.py tests/test_analyser.py
feature command-menu        "Extension: command menu"              specs/extensions EXTENSIONS.md

git add src/main.py
git commit -q -m "App entry point: main loop"
git add -A
git commit -q -m "Add submission files" || true

echo "Done. Branches:"; git branch
echo; git log --oneline --graph | head -30
