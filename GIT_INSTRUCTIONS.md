# Git Contribution Instructions

```bash
git clone https://github.com/AP24110011028/Virtual-Memory-AI-Page-Replacement.git
cd Virtual-Memory-AI-Page-Replacement
git switch main
git pull --ff-only
git switch -c feature/saumika-virtual-memory
```

Use this package to understand the existing engine. Do not recommit unchanged source. Make only genuine documentation, tests or approved simulator changes.

```bash
git status
git diff -- src/walkthrough.py src/test_walkthrough.py docs
git add docs/your-approved-simulator-document.md
git diff --cached
git commit -m "docs/simulator: document virtual memory simulation workflow"
git push -u origin feature/saumika-virtual-memory
```

Open a pull request to `main`. Never overwrite teammates' policy/model changes. Resolve shared-file conflicts by updating from `main`, reviewing both versions, preserving interfaces, rerunning `python3 -m unittest src.test_walkthrough -v`, and requesting review.

