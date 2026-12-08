# Normalized application snapshots

The Python 3.9+ commands accept one UTF-8 JSON object with an `observations` array. Combine the rows you verify from your own notes, tracker or records. This is the repository's own format. Prepare it locally from the fields you need.

| Observation field | Meaning |
| --- | --- |
| `application_id` | Case-sensitive ID you assign to an actual application. Use 1–128 characters drawn from ASCII letters, numbers, `.`, `_`, `:` and `-`, beginning with a letter or number. Use the same ID across snapshots of the same application and a different ID for other applications, even with identical employer and role. |
| `company`, `role` | Supplied, nonempty single-line labels. Leading and trailing whitespace is discarded. Keep both labels consistent within an ID. |
| `applied_on` | Verified application date as `YYYY-MM-DD`, `null` or omitted when unknown. Use UTC for the relevant date. A known date must be on or before that row's observation date. |
| `observed_at` | Time when this state was recorded, in exact UTC format `YYYY-MM-DDTHH:MM:SSZ`. Rows can arrive in any order. |
| `status` | `pending`, `interview`, `offer`, `rejected`, `withdrawn`, `hired` or `unknown`. Use `pending` for a known outstanding submission and `unknown` when the state is unrecorded or unclear. |

Reconciliation groups rows by ID and sorts each history by normalized UTC observation time. An ID with a changed employer/role or conflicting known application dates requires correction. Matching statuses for the same ID and timestamp collapse into one observation and retain the original one-based row numbers. A same-time status conflict requires correction. The latest status is the one at the greatest observed timestamp, including when that status is `unknown`.

The cohort report also requires `cohort.start` and `cohort.end` (`YYYY-MM-DD`) and `cohort.as_of` (UTC timestamp). All boundaries are inclusive, and the window must end on or before the cutoff's UTC date. The tool validates the input rows and reconciles only observations dated through the cutoff. It uses known applied dates available by then. Among IDs observed by then it reports unknown applied dates and out-of-window dates separately. The denominator is all eligible IDs, including those with pending or unknown status. Each ID contributes its latest state once. The interview, offer and hired milestones count an ID once per explicitly observed state, so their counts can overlap. An empty cohort has unavailable shares.

[LinkedIn's job tracker documentation](https://www.linkedin.com/help/linkedin/answer/a8684146) describes its own stage labels. Map only states you can verify before preparing the local JSON.
