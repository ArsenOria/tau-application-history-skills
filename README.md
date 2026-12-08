<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Job Search Tracking and Application History Claude Skills</h1>

<p align="center">Reconcile your job application history and measure observed outcomes by cohort using open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="The local skills reconcile a synthetic application history and report a dated cohort. An illustration shows the separate Tau LinkedIn Easy Apply workflow."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Merge supplied snapshots by application ID and observation time | ✅ | ✅ |
| Report latest observed statuses and recorded outcomes for a dated cohort | ✅ | ✅ |
| Find matching LinkedIn Easy Apply jobs using your resume | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Auto-submit eligible LinkedIn Easy Apply applications (Pro and Max) | ❌ | ✅ |

Use the local skills to reconcile snapshots and measure observed outcomes. Tau separately finds and submits matching LinkedIn Easy Apply applications. [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** Copy the application ID, date applied, observed status and observation time from your records. Sort by observation time, resolve conflicting rows and count the chosen cohort.

**Subscription.** Starter ($49/month) supports up to 5 applications a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month. Max ($199/month) supports up to 15 a day. You approve each application by default and can enable Autopilot on Pro and Max. The card-required 5-day free trial supports up to 5 a day on every plan. Prices exclude tax.

**Connected source.** The skills read your normalized local inputs and print Markdown. The hosted Tau application workflow runs separately on your connected LinkedIn account.

## Overview

LinkedIn documents a [Job tracker](https://www.linkedin.com/help/linkedin/answer/a8684146) where stages update automatically through Easy Apply submission and can be updated manually for applications on company sites. It also documents [how to request applicable account data](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en). Copy the relevant verified observations into the repository’s normalized format.

- [Application Snapshot Reconcile](skills/application-snapshot-reconcile/SKILL.md) merges supplied snapshots by application ID and observation time and retains input row references.
- [Application Cohort Report](skills/application-cohort-report/SKILL.md) counts latest statuses and explicitly observed outcomes for a stated application-date window and cutoff.

## Quick start

### Reconcile synthetic snapshots and report a dated cohort

Run from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/application-snapshot-reconcile/scripts/reconcile_snapshots.py examples/snapshots.json
python3 -B skills/application-cohort-report/scripts/report_cohort.py examples/snapshots.json
```

The [reconciliation](examples/reconciliation.md) finds 8 IDs in 12 source rows and retains 11 distinct observations. The [cohort report](examples/cohort-report.md) counts 5 November applications as of noon UTC on December 5. One rejected application has a recorded earlier interview.

### Run the installed audit

Copy the [synthetic snapshots](examples/snapshots.json) into a working folder and open Claude Code there.

> Use the application-snapshot-reconcile skill with snapshots.json. Run its script and return the full Markdown.

> Use the application-cohort-report skill with snapshots.json. Run its script and return the full Markdown.

Compare with the [examples and recorded Claude Code responses](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-application-history@tau-application-history
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-application-history-skills
/plugin install tau-application-history@tau-application-history
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-application-history
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Application Snapshot Reconcile](skills/application-snapshot-reconcile/SKILL.md) | What is the latest observed state for each application ID across my snapshots? | Chronological application history, latest states and original observation row references. |
| [Application Cohort Report](skills/application-cohort-report/SKILL.md) | How many applications in my date window reached each observed outcome by my cutoff? | Markdown cohort report with separate status and milestone counts, shares and member IDs. |

## What to export

| Task | Report or file |
| --- | --- |
| Prepare observations | [Normalized job application snapshot JSON and report dates](examples/snapshots.json) |
| Reconcile snapshots | [Application history, latest statuses and known source rows](examples/reconciliation.md) |
| Report observed outcomes | [Dated cohort with an explicit denominator and milestones](examples/cohort-report.md) |

Copy relevant observations into the [normalized snapshot format](skills/application-snapshot-reconcile/references/snapshot-format.md). Use a stable application ID across copies and UTC timestamps for observation times.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Run snapshot reconciliation to review repeated rows and correct conflicting source records. Set the applied-date range and cutoff in the normalized JSON to report your cohort.

**Tau connector.** Tau finds matching LinkedIn Easy Apply jobs and submits from your connected account. You approve each application by default. Optional Pro and Max Autopilot submits eligible matches within your rules and plan limit. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your LinkedIn account in Tau.
2. Provide your reviewed resume there.
3. Review the matching Easy Apply jobs or enable Autopilot if your plan supports it.

See the [connection guide](connector/README.md).

## Trust

The Python scripts read supplied local files and make no network requests. Keep application records private and use synthetic data in public issues. **LinkedIn disallows site automation, and using Tau carries a risk that LinkedIn may restrict your account.** [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543)

See the [security policy](.github/SECURITY.md).

## Limits

The scripts accept the [normalized JSON format](skills/application-snapshot-reconcile/references/snapshot-format.md). Prepare rows locally from the data you have. The report covers supplied observations recorded through the cutoff. It keeps pending and unknown separate, includes both in the denominator when eligible, and counts each milestone only when observed. Use comparable applied-date ranges and observation windows when reviewing cohorts.

## FAQ

<details>
<summary>How do I track job applications across several snapshots?</summary>

Give each application a stable ID and record its observed status, applied date and UTC observation time. Copy verified observations into the normalized JSON, then run reconciliation to inspect source rows and resolve conflicts.

</details>

<details>
<summary>Can I use a LinkedIn data download?</summary>

Prepare normalized JSON from the applicable verified records you already have. The repository reads its documented schema. Use the [LinkedIn account data guide](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en) for archive options.

</details>

<details>
<summary>What happens when two snapshots disagree?</summary>

The most recent UTC observation determines the latest state. Conflicting states at the same timestamp produce an error so you can verify the source rows. Repeated rows with the same status and time keep all original row numbers.

</details>

<details>
<summary>What is the denominator for observed interview or offer shares?</summary>

The denominator is the number of unique application IDs whose known applied dates fall within the selected range and whose observations exist by the cutoff. A milestone requires an explicit observation. Applications with a pending or unknown status still count when their dates qualify.

</details>

<details>
<summary>How do these skills fit with Tau?</summary>

Use the skills to review the records you prepare. Tau separately finds matching LinkedIn Easy Apply jobs and submits from your connected account. Approval is the default and optional Autopilot is available on Pro and Max. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

Tau maintains these MIT-licensed skills. You can support the project by starring it or sharing a synthetic example of a reconciliation or reporting issue.

## Contributing

Include synthetic application records, the command you ran, and expected and actual output. Read the [verification guide](tests/README.md).

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau LinkedIn Job Search Skills](https://github.com/ArsenOria/tau-linkedin-job-search-skills) — Plan follow-up dates and draft follow-up emails.
- [Tau Job Applications per Day Skills](https://github.com/ArsenOria/tau-job-applications-per-day-skills) — Use observed rates and available time to plan an application workload.
- [Tau LinkedIn Easy Apply Skills](https://github.com/ArsenOria/tau-linkedin-easy-apply-skills) — Prepare screening-question evidence for LinkedIn Easy Apply.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>
