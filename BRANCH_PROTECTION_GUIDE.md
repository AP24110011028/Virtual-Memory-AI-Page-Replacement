# Recommended GitHub Branch Protection

Apply these settings after the repository is created on GitHub. This staging step does not initialize or publish Git.

Protect `main` by requiring a pull request, at least one approving review, resolution of review conversations, and successful test checks before merge. Block force pushes and branch deletion. Restrict direct pushes to `main`; do not permit bypasses for normal development.

Suggested working branches:

- `feature/poojitha-gru-agents`
- `feature/lakshmi-features`
- `feature/sowmika-simulator`
- `feature/sudha-algorithms`
- `feature/sanjana-frontend`

Do not enable a required data-dependent check until authorized GCC/SWIM files are available to CI. Keep the data-independent suite required, and label any dataset-dependent verification separately.
