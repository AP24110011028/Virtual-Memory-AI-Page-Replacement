# Git Contribution Instructions

```bash
git clone https://github.com/AP24110011028/Virtual-Memory-AI-Page-Replacement.git
cd Virtual-Memory-AI-Page-Replacement
git switch main
git pull --ff-only
git switch -c feature/sanjana-frontend
```

Use this package as reference. Do not blindly copy files already present in the repository. Make only genuine, approved frontend documentation, tests or improvements.

Review before staging:

```bash
git status
git diff -- app/streamlit_app.py docs tests src/test_workflow_dashboard.py
```

Stage only intended files, for example:

```bash
git add docs/your-approved-frontend-document.md
git diff --cached
git commit -m "docs/frontend: document dashboard implementation and visualization"
git push -u origin feature/sanjana-frontend
```

Open a pull request targeting `main`. Never force-push shared work, overwrite verified CSVs/models, or resolve a shared-file conflict by accepting one whole side without review. Rebase or merge the updated `main`, inspect conflict markers, keep scientific behavior unchanged, rerun relevant tests, then ask for team review.

