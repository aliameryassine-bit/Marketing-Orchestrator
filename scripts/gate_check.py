#!/usr/bin/env python3
"""Check consistency of a proposed action record. Not an authorization service."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

ACTIONS = {'read', 'draft', 'stage', 'publish', 'spend', 'change', 'send', 'deploy', 'schedule', 'upload'}
EXTERNAL = ACTIONS - {'read', 'draft'}


def fingerprint(record):
    return hashlib.sha256(json.dumps(record['payload'], sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def money(value):
    if not isinstance(value, str):
        raise ValueError('money must be a decimal string')
    try:
        n = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError('invalid money') from exc
    if not n.is_finite() or n < 0:
        raise ValueError('money must be finite and nonnegative')
    return n


def check(r, now=None):
    now = now or datetime.now(timezone.utc)
    errors = []
    def need(condition, message):
        if not condition:
            errors.append(message)
    if not isinstance(r, dict):
        return ['record must be an object']
    action = r.get('action')
    if not isinstance(action, str) or action not in ACTIONS:
        return ['unknown action']
    need(isinstance(r.get('payload'), dict), 'payload must be an object')
    for key in ('client_id', 'action_id'):
        need(isinstance(r.get(key), str) and bool(r[key].strip()), f'missing {key}')
    try:
        cost = money(r.get('cost'))
    except ValueError as exc:
        errors.append(str(exc)); cost = None
    if action in {'read', 'draft'}:
        need(cost == 0, 'read/draft must be zero cost')
    if action != 'draft':
        for key in ('client_id', 'account_id'):
            need(isinstance(r.get(key), str) and bool(r[key].strip()) and r[key] == r.get('verified_' + key), f'{key} mismatch or missing')
        for key in ('identity_verified', 'permission_verified'):
            need(r.get(key) is True, f'{key} required')
    if action not in EXTERNAL:
        return errors
    for key in ('state_verified', 'rights_verified'):
        need(r.get(key) is True, f'{key} required')
    need(isinstance(r.get('rollback_plan'), str) and bool(r['rollback_plan'].strip()), 'rollback plan required')
    need(r.get('compliance_verified') is True, 'compliance check required')
    exposure = r.get('media_spend_exposure')
    need(type(exposure) is bool, 'media spend exposure must be explicitly classified')
    if action == 'spend':
        need(exposure is True, 'spend action must be classified as media exposure')
    if exposure is True:
        need(cost is not None and cost > 0, 'media exposure requires positive bounded cost')
        need(r.get('tracking_verified') is True, 'tracking check required')
    a = r.get('approval')
    if not isinstance(a, dict):
        return errors + ['specific approval required']
    need(a.get('approved') is True, 'approval not granted')
    for key in ('client_id', 'account_id', 'action_id', 'action'):
        need(a.get(key) == r.get(key), f'approval {key} mismatch')
    try:
        need(a.get('payload_sha256') == fingerprint(r), 'approval payload mismatch')
    except (KeyError, TypeError, ValueError):
        errors.append('invalid payload fingerprint')
    try:
        expires = datetime.fromisoformat(a['expires_at'].replace('Z', '+00:00'))
        need(expires.tzinfo is not None and expires > now, 'approval expired or missing timezone')
    except (KeyError, TypeError, ValueError, AttributeError):
        errors.append('invalid approval expiry')
    try:
        maximum = money(a.get('max_cost'))
        need(cost is not None and cost <= maximum, 'approved cost exceeded')
    except ValueError as exc:
        errors.append('approval ' + str(exc))
    if exposure is True or (cost is not None and cost > 0):
        currency = r.get('currency')
        need(isinstance(currency, str) and re.fullmatch('[A-Z]{3}', currency) is not None and currency == a.get('currency'), 'currency mismatch or missing')
        need(r.get('committed_budget_checked') is True, 'committed budget not checked')
        try:
            need(cost is not None and cost <= money(r.get('remaining_budget')), 'remaining budget exceeded')
        except ValueError as exc:
            errors.append('remaining budget ' + str(exc))
    return errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fingerprint', action='store_true')
    p.add_argument('record')
    args = p.parse_args()
    try:
        with open(args.record, encoding='utf-8') as f:
            r = json.load(f)
        if args.fingerprint:
            print(fingerprint(r)); return 0
        errors = check(r)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        errors = [str(exc)]
    print(json.dumps({'status': 'BLOCK' if errors else 'PASS', 'errors': errors, 'note': 'Record consistency only; verify real authorization and live state separately.'}, indent=2))
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
