# Intent: Add Multiply on a New Branch and Push

## Goal
Create a new Git branch from the current commit, add `multiply(a, b)` to the existing calculator module, verify everything with unit tests, commit, and push the branch to the remote repository.

## Steps
1. Create and switch to a new branch: `git checkout -b feat/multiply`.
2. Open the existing `calc.py` and keep `add(a, b)` and `subtract(a, b)` intact.
3. Add `multiply(a, b)` to `calc.py`.
4. Update `test_calc.py` to keep the existing tests and add unit tests covering `multiply`.
5. Run the tests in the terminal (`pytest -q` or `python -m unittest test_calc.py`).
   - If any test fails, fix only the failing code and re-run (max 4 attempts).
6. ONLY if all tests pass (exit code 0):
   - Stage only the modified files: `git add calc.py test_calc.py intents/002-multiply.md`
   - Commit with: `git commit -m "feat: add multiply function"`
   - Push the new branch to remote: `git push -u origin feat/multiply`

## Constraints
- Do NOT add `divide`.
- Do NOT push directly to `main` or `master`.
- Do NOT modify any unrelated files.