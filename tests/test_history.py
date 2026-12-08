import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECONCILE = ROOT / 'skills/application-snapshot-reconcile/scripts/reconcile_snapshots.py'
REPORT = ROOT / 'skills/application-cohort-report/scripts/report_cohort.py'


class ApplicationHistoryTests(unittest.TestCase):
    def setUp(self):
        self.input = json.loads((ROOT / 'examples/snapshots.json').read_text())

    def run_script(self, script):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'snapshots.json'
            path.write_text(json.dumps(self.input), encoding='utf-8')
            return subprocess.run([sys.executable, '-B', str(script), str(path)], text=True, capture_output=True)

    def test_collapses_duplicate_row_and_preserves_both_sources(self):
        result = self.run_script(RECONCILE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Source rows: **12** · Unique observations: **11**', result.stdout)
        self.assertIn('| `A01` | 2026-11-05T08:00:00Z | pending | 3, 6 |', result.stdout)

    def test_distinct_ids_with_same_employer_and_role_remain_distinct(self):
        result = self.run_script(RECONCILE)
        self.assertIn('| `A01` | Larkspur Capacity | Operations Analyst |', result.stdout)
        self.assertIn('| `A02` | Larkspur Capacity | Operations Analyst |', result.stdout)

    def test_timestamp_precedence_over_input_order(self):
        result = self.run_script(RECONCILE)
        self.assertIn('| `A01` | Larkspur Capacity | Operations Analyst | 2026-11-03 | rejected at 2026-12-07T10:00:00Z |', result.stdout)

    def test_rejects_contradictory_statuses_at_one_time(self):
        self.input['observations'][5]['status'] = 'unknown'
        result = self.run_script(RECONCILE)
        self.assertEqual(result.returncode, 2)
        self.assertIn('A01 has conflicting statuses', result.stderr)
        self.assertFalse(result.stdout)

    def test_rejects_conflicting_known_dates(self):
        self.input['observations'][5]['applied_on'] = '2026-11-02'
        result = self.run_script(RECONCILE)
        self.assertEqual(result.returncode, 2)
        self.assertIn('conflicting employer, role or applied dates', result.stderr)

    def test_rejects_application_date_after_observation(self):
        self.input['observations'][0]['applied_on'] = '2026-12-08'
        self.assertIn('applied_on falls after observed_at', self.run_script(RECONCILE).stderr)

    def test_rejects_dates_without_utc_time(self):
        self.input['observations'][0]['observed_at'] = '2026-12-07'
        self.assertIn('must be a UTC timestamp', self.run_script(RECONCILE).stderr)

    def test_cutoff_keeps_pending_and_discards_later_known_date(self):
        result = self.run_script(REPORT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('**5 application IDs**', result.stdout)
        self.assertIn('| pending | 1 | 20.0% | `A01` |', result.stdout)
        self.assertIn('| unknown | 1 | 20.0% | `A04` |', result.stdout)
        self.assertIn('**1** outside applied dates · **1** with unknown applied date', result.stdout)
        self.assertNotIn('`A07`', result.stdout)
        self.assertNotIn('`A08`', result.stdout)

    def test_explicit_milestones_only_and_inclusive_cutoff(self):
        result = self.run_script(REPORT)
        current, milestones = result.stdout.split('## Explicitly observed milestones')
        self.assertIn('| interview | 0 | 0.0% | — |', current)
        self.assertIn('| interview | 1 | 20.0% | `A03` |', milestones)
        self.assertIn('| offer | 1 | 20.0% | `A02` |', milestones)
        self.assertIn('| hired | 1 | 20.0% | `A05` |', milestones)

    def test_later_conflict_does_not_change_earlier_report(self):
        original = self.run_script(REPORT).stdout
        conflict = copy.copy(self.input['observations'][0])
        conflict['status'] = 'hired'
        self.input['observations'].append(conflict)
        result = self.run_script(REPORT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(original, result.stdout)

    def test_empty_cohort_has_unavailable_shares(self):
        self.input['observations'] = self.input['observations'][-1:]
        result = self.run_script(REPORT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('**0 application IDs**', result.stdout)
        self.assertIn('| unknown | 0 | Unavailable | — |', result.stdout)

    def test_rejects_cutoff_before_cohort_ends(self):
        self.input['cohort']['as_of'] = '2026-11-29T23:59:59Z'
        result = self.run_script(REPORT)
        self.assertEqual(result.returncode, 2)
        self.assertIn('cohort.start <= cohort.end', result.stderr)

    def test_skill_copies_match(self):
        self.assertEqual(RECONCILE.with_name('history.py').read_bytes(), REPORT.with_name('history.py').read_bytes())


if __name__ == '__main__':
    unittest.main()
