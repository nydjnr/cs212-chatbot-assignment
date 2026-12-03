# Tech stack

- **Language:** Python 3.10 or later.
- **Libraries:** standard library only (`re`, `random`, `os`, `datetime`, `unittest`,
  and later `difflib` if chosen for feature 5). Any extra library for an extension is
  named here and justified in that extension's plan.
- **Run:** `python3 src/main.py` from the project root.
- **Test:** `python3 -m unittest discover tests`.
- **Version control:** Git, one branch per feature, merged to `main` when its
  `validation.md` passes.
- **Layout:** code in `src/`, training text and word lists in `data/`, saved
  transcripts in `history/`.
