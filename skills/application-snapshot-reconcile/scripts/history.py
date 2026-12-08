"""Read normalized observations and preserve dated, traceable status history."""

import argparse
import html
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path


STATUSES = ('pending', 'interview', 'offer', 'rejected', 'withdrawn', 'hired', 'unknown')


def parse_date(value, field):
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', value):
        raise ValueError(f'{field} must be a YYYY-MM-DD date')
    return date.fromisoformat(value)


def parse_timestamp(value, field):
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z', value):
        raise ValueError(f'{field} must be a UTC timestamp (YYYY-MM-DDTHH:MM:SSZ)')
    return datetime.fromisoformat(value[:-1]).replace(tzinfo=timezone.utc)


def timestamp(value):
    return value.isoformat(timespec='seconds').replace('+00:00', 'Z')


def label(value, field):
    if not isinstance(value, str) or not value.strip() or any(ord(char) < 32 for char in value):
        raise ValueError(f'{field} must be nonempty text without control characters')
    return value.strip()


def cell(value):
    return re.sub(r'([\\`*_\[\]~|])', r'\\\1', html.escape(value, quote=False))


@dataclass(frozen=True)
class Observation:
    row: int
    application_id: str
    company: str
    role: str
    applied_on: date  # None when the date was unrecorded in this observation.
    observed_at: datetime
    status: str


@dataclass(frozen=True)
class Application:
    application_id: str
    company: str
    role: str
    applied_on: date  # None when every observed row has an unrecorded date.
    history: tuple


def load_input(path):
    document = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(document, dict) or not isinstance(document.get('observations'), list):
        raise ValueError('input must be a JSON object with an observations array')
    observations = []
    for number, row in enumerate(document['observations'], 1):
        prefix = f'observation row {number}'
        if not isinstance(row, dict):
            raise ValueError(f'{prefix} must be an object')
        identity = row.get('application_id')
        if not isinstance(identity, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._:-]{0,127}', identity):
            raise ValueError(f'{prefix} needs a stable application_id')
        status = row.get('status')
        if status not in STATUSES:
            raise ValueError(f'{prefix} has an invalid status; use unknown when unrecorded')
        observed_at = parse_timestamp(row.get('observed_at'), f'{prefix} observed_at')
        applied_on = row.get('applied_on')
        if applied_on is not None:
            applied_on = parse_date(applied_on, f'{prefix} applied_on')
            if applied_on > observed_at.date():
                raise ValueError(f'{prefix} applied_on falls after observed_at')
        observations.append(Observation(number, identity, label(row.get('company'), f'{prefix} company'),
                                        label(row.get('role'), f'{prefix} role'), applied_on, observed_at, status))
    return document, observations


def reconcile(observations):
    by_id = defaultdict(list)
    for observation in observations:
        by_id[observation.application_id].append(observation)
    applications = []
    for identity, rows in sorted(by_id.items()):
        companies_roles = {(row.company, row.role) for row in rows}
        known_dates = {row.applied_on for row in rows if row.applied_on is not None}
        if len(companies_roles) != 1 or len(known_dates) > 1:
            raise ValueError(f'{identity} has conflicting employer, role or applied dates; check the source rows')
        company, role = companies_roles.pop()
        by_time = defaultdict(list)
        for row in rows:
            by_time[row.observed_at].append(row)
        history = []
        for moment, peers in sorted(by_time.items()):
            statuses = {row.status for row in peers}
            if len(statuses) != 1:
                raise ValueError(f'{identity} has conflicting statuses at {timestamp(moment)}; check the source rows')
            history.append((moment, statuses.pop(), tuple(row.row for row in peers)))
        applications.append(Application(identity, company, role, next(iter(known_dates), None), tuple(history)))
    return applications


def command(description, render):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('input', help='normalized JSON file')
    args = parser.parse_args()
    try:
        document, observations = load_input(args.input)
        print(render(document, observations))
    except (OSError, ValueError) as error:
        parser.exit(2, f'Error: {error}\n')
