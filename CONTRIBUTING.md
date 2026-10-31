# Contributing

This is the shared COA repository. It preserves verified evidence while requiring each team member to contribute through their own Git identity, branch, and reviewed pull request.

## Accounts and authorship

- Every contributor must use their own GitHub account and verified commit identity.
- Never rewrite history or fabricate commits to imply historical authorship.
- Commit only work actually performed by the account holder.
- Shared files must remain labelled as shared project dependencies.
- Update the relevant `contributions/<Name>/README.md` only when evidence becomes verifiable through a genuine commit or reviewed pull request.

## Branch workflow

1. Accept the private-repository invitation and clone using your own GitHub account:

   ```bash
   git clone https://github.com/AP24110011028/Virtual-Memory-AI-Page-Replacement.git
   cd Virtual-Memory-AI-Page-Replacement
   ```

2. Start from an up-to-date `main`: `git switch main` followed by `git pull --ff-only origin main`.
3. Create your assigned branch:
   - Poojitha: `feature/poojitha-gru-agents`
   - Lakshmi: `feature/lakshmi-features`
   - Sowmika: `feature/sowmika-simulator`
   - Sudha: `feature/sudha-algorithms`
   - Sanjana: `feature/sanjana-frontend`
4. Add or modify only genuine assigned work. Do not directly overwrite the integrated application or another member's contribution evidence.
5. Run the relevant tests and record the exact result.
6. Review changes with `git diff` and `git status`, then commit with your own identity.
7. Push the personal branch: `git push -u origin <branch-name>`.
8. Open a pull request into `main`; document files, tests, evidence, and scientific impact.
9. Request at least one teammate review and resolve review comments.
10. Merge only after review and applicable checks pass. Do not commit directly to `main` once collaboration begins.

## Commit messages

Use concise, evidence-based messages:

```text
feat(gru): add causal resident-ranking evaluation
test(agents): verify interrupted workflow recovery
docs(scope): document shared simulator dependency
```

Do not use another team member's name as the author of work they did not commit.

## Pull requests and review

Every pull request should include:

- objective and files changed;
- scientific or functional effect;
- tests executed with exact pass/fail counts;
- checkpoint/result checksum impact;
- data-leakage review for GRU changes;
- screenshots only when a UI change is actually rendered and inspected;
- explicit attribution for shared or externally supplied work.

At least one teammate must review every pull request. Changes affecting model evaluation, workflow orchestration, checkpoints, or frozen results require especially careful evidence review. Never alter accepted checkpoints or frozen CSV values merely to make a test pass.

See `BRANCH_PROTECTION_GUIDE.md` for the recommended GitHub settings.

## Testing requirements

Run the smallest relevant tests during development and the documented repository verification before merging. Data-dependent tests require the locally restored datasets described in `dataset/DATASET_AVAILABILITY.md`.

GRU inference must remain causal: next-use distance is a training target only. OPT is the only policy permitted to use future references and must remain labelled as an offline oracle.

## Data, models, and generated files

- Do not commit raw GCC/SWIM traces until redistribution permission is documented.
- Do not commit virtual environments, caches, local SQLite databases, backup copies, or credentials.
- Preserve hashes for approved Original GRU and E3 checkpoints.
- Keep experimental and accepted results clearly separated.
- Never retrain or replace a frozen model without an approved, separately documented experiment.

## Integration

The runnable layout is root-relative. Preserve `app/`, `src/`, `agents/`, `models/`, `dataset/`, `results/`, and `reports/` relationships. Changes that move these directories require an explicit compatibility plan and full regression verification.
