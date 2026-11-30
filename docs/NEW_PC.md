# Moving to a new computer

## 1. What is where
| Where | Holds |
|---|---|
| This public repository (`Stradok/glasgow-ae-early-warning`) | All code, tests, data used by the study, reports, documentation, video scripts |
| Its `initial-prototype` release | The exact prototype package (`Prototype.zip`) |
| Private repository `Stradok/glasgow-ae-private` (owner only) | Ethics forms, university papers, old archives, videos, message drafts, global Claude instructions and Claude Code history |
| Nowhere on GitHub (on purpose) | See section 4 |

## 2. Set up
You need Linux or macOS, `git`, `make`, Python 3 (developed and tested on 3.14.4; other versions are untested, and the pinned
packages may not install on older ones). LaTeX (`latexmk`, `biber`) only if you will rebuild the reports.
```
git clone https://github.com/Stradok/glasgow-ae-early-warning.git
cd glasgow-ae-early-warning
make setup                       # about 3 minutes, needs internet
make test                        # expect: 18 passed, 112 / 112 numbers confirmed, 97 passed
make adduser NAME="Your Name"    # in a normal terminal; accounts are not copied between computers
make demo                        # http://localhost:8000
```
The `make` commands cannot cope with some unusual folder paths in plain scripts; if something fails, clone into a path without spaces.

## 3. Restore the private files (optional)
```
gh auth login                    # or use your usual GitHub sign-in
git clone https://github.com/Stradok/glasgow-ae-private.git
```
Its README says where each folder belongs. The places inside the project that receive private files are git-ignored, so they
will not be published by accident.

## 4. Not backed up, and what to do
| Item | What to do |
|---|---|
| Officer accounts and password hashes (`prototype/accounts/`) | Create new ones with `make adduser`. |
| Demo and run logs (`prototype/output/`) | Recreated when you run the tool. |
| Re-pulled live data (`prototype/data/`) | `make refresh`. |
| Python environment (`analysis/.venv`) | `make setup`. |
| Other students' sample reports | Not copied, because they are other people's work. Download again from GCU Learn. |

## 5. Continue with Claude Code
Open the cloned folder and start Claude Code. It reads `CLAUDE.md`. Ask it to read `docs/PROJECT_STATUS.md` and
`docs/PROJECT_LOG.md` before doing anything.
The old chat history and global instructions are in the private repository's `claude/` folder, with restore steps (resuming the
history on another computer has not been tested).
