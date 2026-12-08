# Synthetic examples

[The normalized application snapshots](snapshots.json) use invented employers, applications, dates and outcomes. Run both commands from the repository root with Python 3.9 or later.

```sh
python3 -B skills/application-snapshot-reconcile/scripts/reconcile_snapshots.py examples/snapshots.json
python3 -B skills/application-cohort-report/scripts/report_cohort.py examples/snapshots.json
```

- [Snapshot reconciliation](reconciliation.md) finds eight distinct application IDs in twelve source rows and keeps eleven unique observations. `A01` and `A02` stay separate even though their employer and role match. The repeated observation for `A01` retains both original row numbers.
- [Cohort report](cohort-report.md) includes five November applications observed by December 5 at noon UTC. The report counts `A03` as rejected at the cutoff and retains its earlier interview milestone. `A07` received its applied date a second after the cutoff, so its applied date is unknown in this report.

The [normalized snapshot format](../skills/application-snapshot-reconcile/references/snapshot-format.md) documents how to prepare your own input. For Claude Code, compare the unedited [reconciliation run](real-run-application-snapshot-reconcile.md) and [cohort report run](real-run-application-cohort-report.md) with the direct outputs above.
