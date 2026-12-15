# Apply the Daily-practice upgrade

This bundle contains proposed changes only. It has not been pushed to GitHub. Extract it outside the repository. Use a clean clone of the original repository; the script refuses dirty worktrees or unexpected rename targets.

```bash
git clone https://github.com/adimazareen/Daily-practice.git
cd Daily-practice
git switch -c improve-portfolio
python /path/to/daily-practice-upgrade/apply_upgrade.py .
git status --short
git diff
```

The script renames `package,json` and `vite,config.js`, replaces the legacy misplaced currency hook with a new hook in `src/hooks`, and copies the proposed files. It does not automatically stage, commit, push, or remove existing compiled artifacts. Review all changes, including new files shown by `git status`.

## Verify before pushing

In both the currency converter and password generator directories, use Node.js 22.12+ and run `npm ci`, `npm run build`, and `npm run dev`. In the password generator also run `node --test tests/password.test.mjs`. The included password tests passed locally using Node 22.16.0; full React builds, ESLint and live browser/API checks were not executed here. Check currency swapping, API error/retry, mobile layout and clipboard manually.

Optional cleanup: the expense tracker already ignores Maven output, but compiled artifacts are still tracked. After verifying that the target directory contains only generated artifacts, untrack it while retaining local copies:

```bash
git rm -r --cached -- "Python/Smart Expense Tracker/java-backend/target"
```

## Next steps

Add screenshots and project-specific README files for other React, PHP and Python projects; review PHP database configuration for credentials; complete missing Android Gradle project setup where needed; add build checks for other projects after confirming they work. The e-commerce frontend references a local backend at port 8080; document or supply its matching API. The expense tracker README mentions a requirements.txt not present in the inspected tree; correct that documentation when reviewing the project. A repository-wide license is an owner decision, so none was added.

Commit the reviewed changes and push to a repository you have permission to write to. Open a pull request rather than overwriting main. No license or original exercise history is changed by this bundle.
