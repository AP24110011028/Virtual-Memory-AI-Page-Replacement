# Git Contribution Instructions

```bash
git clone https://github.com/AP24110011028/Virtual-Memory-AI-Page-Replacement.git
cd Virtual-Memory-AI-Page-Replacement
git switch main
git pull --ff-only
git switch -c feature/sudha-algorithms-evaluation
```

Do not recommit identical source already on `main`. Add only genuine reviewed documentation, tests or approved fixes.

```bash
git status
git diff -- src/policies.py src/test_baselines.py docs
git add docs/your-approved-algorithm-document.md
git diff --cached
git commit -m "docs/algorithms: document replacement policies and evaluation"
git push -u origin feature/sudha-algorithms-evaluation
```

Open a pull request to `main`. Preserve frozen result CSVs. For shared-file conflicts, update from `main`, compare both changes line by line, retain all valid behavior, rerun `python3 -m unittest src.test_baselines -v`, and request review before merging.

