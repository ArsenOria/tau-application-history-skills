"""Report observed application statuses and milestones at a supplied cutoff."""

from collections import Counter
from decimal import Decimal, ROUND_HALF_UP

from history import STATUSES, command, parse_date, parse_timestamp, reconcile, timestamp


def percentage(count, total):
    if not total:
        return 'Unavailable'
    result = (Decimal(count) * 100 / Decimal(total)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    return f'{result}%'


def render(document, observations):
    cohort = document.get('cohort')
    if not isinstance(cohort, dict):
        raise ValueError('cohort must define start, end and as_of')
    start = parse_date(cohort.get('start'), 'cohort.start')
    end = parse_date(cohort.get('end'), 'cohort.end')
    as_of = parse_timestamp(cohort.get('as_of'), 'cohort.as_of')
    if start > end or end > as_of.date():
        raise ValueError('require cohort.start <= cohort.end <= the UTC date of cohort.as_of')
    available = reconcile(row for row in observations if row.observed_at <= as_of)
    eligible = [app for app in available if app.applied_on and start <= app.applied_on <= end]
    total = len(eligible)
    unknown_date = sum(app.applied_on is None for app in available)
    outside = len(available) - total - unknown_date
    current = Counter(app.history[-1][1] for app in eligible)
    heard = {status: [app.application_id for app in eligible if any(event[1] == status for event in app.history)]
             for status in ('interview', 'offer', 'hired')}
    lines = [
        '# Observed application cohort outcomes',
        '',
        f'Applied dates (inclusive): **{start.isoformat()} through {end.isoformat()}**',
        f'Observed through (inclusive, UTC): **{timestamp(as_of)}**',
        f'Cohort denominator: **{total} application IDs**',
        f'Excluded among IDs observed by the cutoff: **{outside}** outside applied dates · **{unknown_date}** with unknown applied date',
        '',
        '## Latest observed status',
        '',
        '| Status | IDs | Share of cohort | Application IDs |',
        '| --- | ---: | ---: | --- |',
    ]
    for status in STATUSES:
        identities = [f'`{app.application_id}`' for app in eligible if app.history[-1][1] == status]
        lines.append(f'| {status} | {current[status]} | {percentage(current[status], total)} | {", ".join(identities) or "—"} |')
    lines.extend(['', '## Explicitly observed milestones', '', '| Status seen by cutoff | IDs | Share of cohort | Application IDs |', '| --- | ---: | ---: | --- |'])
    for status, identities in heard.items():
        source = ', '.join(f'`{identity}`' for identity in identities)
        lines.append(f'| {status} | {len(identities)} | {percentage(len(identities), total)} | {source or "—"} |')
    lines.extend(['', 'Each latest-status row counts an application once. Milestones can overlap across rows and require a matching observation. Shares describe supplied observations.'])
    return '\n'.join(lines)


if __name__ == '__main__':
    command(__doc__, render)
