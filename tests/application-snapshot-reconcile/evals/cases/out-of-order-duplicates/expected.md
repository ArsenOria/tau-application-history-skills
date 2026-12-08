# Application snapshot reconciliation

Application IDs: **8** · Source rows: **12** · Unique observations: **11**

| Application ID | Employer | Role | Applied on | Latest observed status |
| --- | --- | --- | --- | --- |
| `A01` | Larkspur Capacity | Operations Analyst | 2026-11-03 | rejected at 2026-12-07T10:00:00Z |
| `A02` | Larkspur Capacity | Operations Analyst | 2026-11-14 | offer at 2026-12-02T15:00:00Z |
| `A03` | Wrenbridge Tools | Research Coordinator | 2026-11-09 | rejected at 2026-12-04T16:30:00Z |
| `A04` | Loam &amp; Kestrel | Workshop Coordinator | 2026-11-30 | unknown at 2026-12-03T08:00:00Z |
| `A05` | Three Alder Transit | Program Analyst | 2026-11-01 | hired at 2026-12-05T12:00:00Z |
| `A06` | Slatebay Labs | Reporting Specialist | 2026-10-31 | withdrawn at 2026-11-03T09:30:00Z |
| `A07` | Fenlight Services | Project Analyst | 2026-11-19 | interview at 2026-12-05T12:00:01Z |
| `A08` | Aster Vale Supply | Supply Analyst | 2026-11-10 | offer at 2026-12-09T12:00:00Z |

## Status history

| Application ID | Observed at (UTC) | Status | Input rows |
| --- | --- | --- | --- |
| `A01` | 2026-11-05T08:00:00Z | pending | 3, 6 |
| `A01` | 2026-12-07T10:00:00Z | rejected | 1 |
| `A02` | 2026-12-02T15:00:00Z | offer | 4 |
| `A03` | 2026-11-24T11:00:00Z | interview | 5 |
| `A03` | 2026-12-04T16:30:00Z | rejected | 2 |
| `A04` | 2026-12-03T08:00:00Z | unknown | 7 |
| `A05` | 2026-12-05T12:00:00Z | hired | 8 |
| `A06` | 2026-11-03T09:30:00Z | withdrawn | 9 |
| `A07` | 2026-12-02T10:00:00Z | pending | 10 |
| `A07` | 2026-12-05T12:00:01Z | interview | 11 |
| `A08` | 2026-12-09T12:00:00Z | offer | 12 |
