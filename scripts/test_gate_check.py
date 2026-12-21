import copy
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from gate_check import check, fingerprint

NOW = datetime(2026, 12, 21, tzinfo=timezone.utc)


def valid(action='spend'):
    r = dict(client_id='client-a', account_id='account-a', action_id='act-1', action=action,
             payload={'budget': '50', 'campaign': 'test'}, verified_client_id='client-a',
             verified_account_id='account-a', identity_verified=True, permission_verified=True,
             state_verified=True, rights_verified=True, compliance_verified=True,
             tracking_verified=True, media_spend_exposure=(action == 'spend'), rollback_plan='stage reversal for approval', cost='50',
             currency='USD', remaining_budget='100', committed_budget_checked=True)
    r['approval'] = dict(client_id='client-a', account_id='account-a', action_id='act-1', action=action,
                         payload_sha256=fingerprint(r), approved=True, expires_at='2027-01-01T00:00:00Z',
                         max_cost='50', currency='USD', media_spend_exposure=r['media_spend_exposure'])
    return r


class GateTests(unittest.TestCase):
    def test_valid(self): self.assertEqual(check(valid(), NOW), [])
    def test_draft(self): self.assertEqual(check(dict(client_id='a', action_id='d', action='draft', payload={}, cost='0'), NOW), [])
    def test_read(self):
        r = valid('read'); r['cost'] = '0'; del r['approval']; self.assertEqual(check(r, NOW), [])
    def test_read_wrong_account(self):
        r = valid('read'); r['cost'] = '0'; r['verified_account_id'] = 'other'; self.assertTrue(check(r, NOW))
    def test_paid_draft(self):
        r = valid('draft'); self.assertTrue(check(r, NOW))
    def test_blocks(self):
        cases = [
            ('cross-client', lambda r: r.update(verified_client_id='client-b')),
            ('wrong account', lambda r: r.update(verified_account_id='account-b')),
            ('no approval', lambda r: r.pop('approval')),
            ('approval denied', lambda r: r['approval'].update(approved=False)),
            ('expired', lambda r: r['approval'].update(expires_at='2020-01-01T00:00:00Z')),
            ('naive expiry', lambda r: r['approval'].update(expires_at='2027-01-01T00:00:00')),
            ('payload drift', lambda r: r['payload'].update(budget='100')),
            ('action drift', lambda r: r.update(action='publish')),
            ('cost exceeds approval', lambda r: r.update(cost='51')),
            ('cost exceeds remaining', lambda r: r.update(remaining_budget='49')),
            ('currency mismatch', lambda r: r.update(currency='EUR')),
            ('unverified tracking', lambda r: r.update(tracking_verified=False)),
            ('unverified state', lambda r: r.update(state_verified=False)),
            ('unverified permissions', lambda r: r.update(permission_verified=False)),
            ('no rights', lambda r: r.update(rights_verified=False)),
            ('no compliance', lambda r: r.update(compliance_verified=False)),
            ('no rollback', lambda r: r.update(rollback_plan='')),
            ('no committed budget check', lambda r: r.update(committed_budget_checked=False)),
            ('nan', lambda r: r.update(cost='NaN')),
            ('negative', lambda r: r.update(cost='-1')),
            ('numeric instead of decimal string', lambda r: r.update(cost=50)),
        ]
        for name, mutate in cases:
            with self.subTest(name=name):
                r = valid(); mutate(r); self.assertTrue(check(r, NOW))
    def test_paused_stage_requires_approval(self):
        r = valid('stage'); r['cost']='0'; r['payload']={'status':'PAUSED'}; del r['approval']; self.assertTrue(check(r, NOW))
    def test_schedule_requires_approval(self):
        r = valid('schedule'); r['cost']='0'; del r['approval']; self.assertTrue(check(r, NOW))
    def test_budget_change_requires_tracking(self):
        r = valid('change')
        r['media_spend_exposure'] = r['approval']['media_spend_exposure'] = True
        self.assertEqual(check(r, NOW), [])
        r['tracking_verified'] = False
        self.assertIn('tracking check required', check(r, NOW))
    def test_unclassified_exposure(self):
        r = valid('change'); del r['media_spend_exposure']; self.assertTrue(check(r, NOW))
    def test_zero_exposure_cost(self):
        r = valid(); r['cost']='0'; self.assertTrue(check(r, NOW))
    def test_free_approved_stage(self):
        r = valid('stage'); r['cost']='0'; r['payload']={'status':'PAUSED'}; r['approval']['payload_sha256']=fingerprint(r); self.assertEqual(check(r, NOW), [])
    def test_fingerprint_order_independent(self):
        r = valid(); s=copy.deepcopy(r); s['payload'] = dict(reversed(list(s['payload'].items()))); self.assertEqual(fingerprint(r), fingerprint(s))

    def test_exposure_cannot_be_added_to_a_read_or_draft(self):
        for action in ('read', 'draft'):
            r = valid(action)
            r.update(cost='0', media_spend_exposure=True)
            self.assertIn('read/draft cannot expose spend', check(r, NOW))

    def test_approval_exposure_is_bound_both_ways(self):
        for actual, approved in ((True, False), (False, True), (False, 0), (True, 1), (False, None)):
            r = valid('change')
            r['media_spend_exposure'] = actual
            r['approval']['media_spend_exposure'] = approved
            self.assertIn('approval media exposure missing or changed', check(r, NOW))

    def test_external_writes_must_have_a_payload(self):
        r = valid('send')
        r['payload'] = {}
        r['approval']['payload_sha256'] = fingerprint(r)
        self.assertTrue(check(r, NOW))

    def test_plain_money(self):
        for value in ('1_0', '1e1', ' 10', '+1', '.50', '５', '1.', True):
            with self.subTest(value=value):
                r = valid()
                r['cost'] = value
                self.assertTrue(check(r, NOW))

    def test_ambiguous_expiry_and_exact_boundary(self):
        for stamp in ('2026-12-21T00:00:00Z', '2027-01-01', '2027-01-01T04:30:00+04:30',
                      '2027-01-01X00:00:00Z', '2027-01-01T00:00:00+00:60', 1, None):
            with self.subTest(stamp=stamp):
                r = valid()
                r['approval']['expires_at'] = stamp
                self.assertTrue(check(r, NOW))

    def test_malformed_records_fail_closed(self):
        for bad in (None, [], {}, {'action': []}, {'action': 'draft', 'payload': [1]}):
            self.assertTrue(check(bad, NOW))
        r = valid('draft')
        r.update(cost='0', payload={'metric': float('inf')})
        self.assertTrue(check(r, NOW))

    def test_cli_rejects_duplicate_fields_and_invalid_numbers(self):
        script = Path(__file__).with_name('gate_check.py')
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'record.json'
            for raw in ('{"payload":{"price":9,"price":0}}', '{"payload":{"x":NaN}}',
                        '{"payload":{"x":1e999}}', '{"payload":null}'):
                path.write_text(raw, encoding='utf-8')
                out = subprocess.run([sys.executable, str(script), '--fingerprint', str(path)],
                                     capture_output=True, text=True)
                self.assertEqual(out.returncode, 1)
                self.assertEqual(json.loads(out.stdout)['status'], 'BLOCK')


if __name__ == '__main__': unittest.main(verbosity=2)
