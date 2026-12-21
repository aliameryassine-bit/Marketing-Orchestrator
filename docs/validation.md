# Validation and test scope

## What the repository can check locally

The Python helper checks consistency within a proposed action record. Its supplied test suite exercises valid records and several invalid conditions, including identity mismatches, missing approvals, expired approvals, changed payloads, cost overruns and missing verification flags.

Run the suite from the repository root:

```bash
python3 scripts/test_gate_check.py
```

There are 13 test methods. One method contains 21 failure-condition subcases. The suite uses a fixed date in its fixtures so expiry checks do not depend on the date of the test run. The scripts use the Python standard library and make no network calls.

### Release consistency

Run the publication check with Python 3.9 or later:

```bash
python3 tools/verify_package.py
```

It checks ZIP integrity, compares the 12 packaged skill files against their repository counterparts byte for byte, and checks relative links in Markdown documentation. This keeps the standalone download aligned with the published source. Human-facing documentation and CI tooling stay outside the skill ZIP.

Both commands run in [GitHub Actions](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml) on `main` pushes and pull requests. The workflow uses read-only repository permissions and does not access marketing accounts.

Check an individual prepared record with:

```bash
python3 scripts/gate_check.py path/to/action-record.json
```

The result includes `PASS` or `BLOCK`, an error list and a reminder that actual authorization and live state require separate verification. The process exits with `0` for a passing record and a nonzero status for a blocked record.

## What a passing test does not establish

| Area | Additional validation required |
| --- | --- |
| Human approval | Verify the actual approval source and scope |
| Account identity and permissions | Verify the connected provider and the correct client account |
| Client isolation | Verify the chosen storage and tool configuration |
| Budget enforcement | Check real commitments, provider state and allowed exposure |
| SEO and GEO work | Audit the actual site and record the evidence and sample limitations |
| Campaign or website changes | Test the authorized change and inspect provider readback |
| Recurring work | Create and run a real scheduler test with durable state and deduplication |
| Business outcomes | Measure a live pilot with sufficient data and an agreed decision rule |

The checker does not authenticate approvals, query live accounts, store records, enforce a provider's spending limits or execute actions. Its verification flags are assertions supplied by the caller, so they must reflect checks that actually happened.

## Scenario walkthroughs

[Scenario checks](../references/scenario-checks.md) contains 12 documented situations and expected handling. They help review the workflow design. They are not automated live integration tests and are not evidence of campaign performance.

## Live pilot acceptance

Before declaring a client channel operational:

1. Read a known sample from the correct account or data source.
2. Reconcile a closed reporting period with client records.
3. Verify tracking and consent behavior where applicable.
4. Review the brief, first drafts and a bounded pilot action.
5. Execute only an authorized change, then inspect the result.
6. If recurring work is required, verify one scheduled run and its state handling.
7. Evaluate the result after sufficient volume and conversion lag.

Record failures and remaining limitations. A local helper test passing is one piece of evidence in that process.
