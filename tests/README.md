# Verification

Run from the repository root with Python 3.9 or later.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B .github/scripts/validate_repo.py
```

The tests exercise duplicate observations, temporal precedence, same-time conflicts, late applied dates, equal employer and role labels, inclusive cohort boundaries and empty-cohort shares. Each skill directory supplies an exact-output prompt, expected Markdown, trigger examples, two eval cases and notes from an isolated Claude Code run.

- Snapshot reconciliation [prompt](application-snapshot-reconcile/prompt.md), [expected output](application-snapshot-reconcile/expected.md) and [run](application-snapshot-reconcile/runs.md).
- Cohort reporting [prompt](application-cohort-report/prompt.md), [expected output](application-cohort-report/expected.md) and [run](application-cohort-report/runs.md).
