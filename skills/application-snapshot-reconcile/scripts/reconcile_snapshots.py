"""Print normalized application history with exact source rows."""

from history import cell, command, reconcile, timestamp


def render(_document, observations):
    applications = reconcile(observations)
    count = sum(len(application.history) for application in applications)
    lines = [
        '# Application snapshot reconciliation',
        '',
        f'Application IDs: **{len(applications)}** · Source rows: **{len(observations)}** · Unique observations: **{count}**',
        '',
        '| Application ID | Employer | Role | Applied on | Latest observed status |',
        '| --- | --- | --- | --- | --- |',
    ]
    for app in applications:
        moment, status, _rows = app.history[-1]
        applied = app.applied_on.isoformat() if app.applied_on else 'Unknown'
        lines.append(f'| `{app.application_id}` | {cell(app.company)} | {cell(app.role)} | {applied} | {status} at {timestamp(moment)} |')
    lines.extend(['', '## Status history', '', '| Application ID | Observed at (UTC) | Status | Input rows |', '| --- | --- | --- | --- |'])
    for app in applications:
        for moment, status, rows in app.history:
            source = ', '.join(str(row) for row in rows)
            lines.append(f'| `{app.application_id}` | {timestamp(moment)} | {status} | {source} |')
    if not applications:
        lines.extend(['', 'No observations were supplied.'])
    return '\n'.join(lines)


if __name__ == '__main__':
    command(__doc__, render)
