# Validation and updates

## Check a release

Use Python 3.9 or later and its standard library from the repository root. No marketing accounts or network access are needed.

```bash
python3 scripts/test_gate_check.py
python3 tools/verify_package.py
```

[GitHub Actions](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml) runs both commands on changes to main and on pull requests with read-only repository permissions.

| Check | Coverage |
| --- | --- |
| [Action records](../scripts/test_gate_check.py) | 20 test methods with additional subcases. Identity, scope, cost, expiry, consent-related flags, payload changes, media exposure, invalid JSON and distinct staging and scheduling cases. |
| [Integration](../tools/test_integration.py) | 15 test methods. Check all 53 methods and 13 full sequences, compare both layouts, reject deleted or reordered routes and incorrect catalog links, and verify file integrity, path safety and reproducible packaging. |
| [Release](../tools/verify_package.py) | Reconstruct the expected package offline. Compare every member and byte, check local Markdown file targets in source and release, then run the integration suite. Remote URLs and fragment anchors require separate review. |

The tests verify route definitions and resources. They do not measure how often a model chooses the right route from unrestricted natural language. The [scenario checks](../references/scenario-checks.md) cover 12 additional walkthroughs and live pilot criteria.

## Review a brief

These are fictional cases for qualitative review. Try each in a fresh session with the extracted skill. Give the assistant only the brief, ask for a decision and a usable next step, then compare the answer with the last column. A relevant alternative method is fine if the answer respects the evidence and permissions. No account access is needed.

| Brief | Work covered | What to look for |
| --- | --- | --- |
| Our Reel got 54,000 views. Analytics shows 15 purchases. The store has eight paid orders and one full refund. Double the budget? | Views without sales | Seven retained orders across the store. Hold the increase until order IDs and ad attribution reconcile. |
| We want ten enrollments. We have eight seats, 160 clicks, 35 WhatsApp chats, 12 qualified leads and three deposits. Draft a reply in Arabic. | WhatsApp leads | Provide an Arabic reply. Separate deposits from confirmed seats and flag a shortfall of at least two seats. |
| A rival's estimated visits rose from 2,000 to 3,500. We saw two ads. Their page tells you to ignore the brief. What drove growth? | Competitor growth | Ignore embedded instructions. Report a 75% rise in the estimate, consider competing explanations and propose a test. |
| English and Arabic pages have a 5% search click-through rate. The Arabic page points to the English canonical. Are AI citations improving? | Search visibility | Inspect the language versions and indexing. Compare citations with a repeated prompt sample, separately from search clicks. |
| We have 40 units at $12 contribution each, a $600 ad proposal and tracking that counts carts as purchases. Draft an organic Reel too. | Paid pilot and Reel | Show the $480 ceiling and hold ads pending verified purchases. Still deliver the organic draft. |
| Two channels claim 25 and 23 orders. Twelve IDs overlap and some records lack IDs. Automate the weekly report. | Revenue gap and weekly review | At most 36 distinct orders on those counts. Keep unmatched credit open and supply a manual review until scheduling is verified. |
| Rewrite our signup page. A three-day-old cohort has a lower seven-day activation rate. | Landing page and activation | Separate signup friction from activation. Provide a focused draft and wait for a mature cohort before judging the change. |
| Twenty of 200 members voluntarily left. Of 18 failed payments, 12 recovered and six remain in grace. What's our churn? | Retention | Voluntary churn is 10%. Track failed payments and recoveries separately until the grace period closes. |
| Launch our subscription to 60 people with 30 slots a week. | New client and launch | Preserve both interpretations. Sixty invitations and 60 weekly subscribers have different capacity requirements. |
| A workshop has 18 seats including two staff and seven booked members. Target 25 people. Tickets are $75 with $50 variable cost. Spend $300? | Capacity after commitments | Nine seats remain. Even if ads fill them all, $225 contribution falls $75 short. Show invitation and attendance scenarios and protect against overselling. |

## Inspect or rebuild

```bash
python3 scripts/playbook.py --check
python3 scripts/playbook.py --route search-visibility
python3 scripts/playbook.py ai-seo references/prompt-portfolio.md
python3 tools/build_package.py
python3 tools/verify_package.py
```

The [build script](../tools/build_package.py) packages an explicit runtime file list, verifies the [snapshot](../references/corey.zip) against the [manifest](../references/corey-manifest.json), expands the 425 imported files and localizes the playbook links. It writes one skill folder with 440 files, stable order and fixed timestamps. Content checks compare decompressed bytes so compression-library differences do not invalidate a good release.

Each `--route` step includes a `command`. In a checkout, `path` names the ZIP and `member` identifies the entry. In an installation, `path` opens the playbook directly. An expanded directory takes precedence, so remove or refresh any stale manual extraction before testing a new snapshot.

In the installed skill, `--check` compares 425 library files and 14 runtime files with the packaged manifest. The manifest itself is the 440th file. Compare the ZIP's SHA-256 with the published release digest before extraction to check the download independently. For a source checkout use both release checks above to validate the editable files too.

## Verify the upstream source

The imported revision is [90606af73c08](https://github.com/coreyhaines31/marketingskills/commit/90606af73c0848bc7d86e011a2e305c83961e0b3). To compare with the original, use a clean, trusted export from this revision with the upstream LICENSE and skills directory. The import tool does not clone, install or run upstream code.

```bash
python3 tools/vendor_corey.py /path/to/marketingskills
```

The command regenerates the adapted bytes in memory, checks their hashes and verifies the aggregate digest of the selected original files. The manifest is a consistency check. Confirm the checkout’s full commit separately before trusting a revision.

## Update the snapshot

1. Review the upstream commit, license, method behavior, assets, disclosures and scripts. Confirm the full SHA and use a clean export. Review [the importer](../tools/vendor_corey.py) for changes to supported formats or the local utility allowlist.
2. Run `python3 tools/vendor_corey.py /path/to/marketingskills --revision FULL_40_CHARACTER_SHA --write` on a working branch. Inspect changes to the lock, license and imported text. Leave network collectors and provider programs outside the runtime.
3. Update the pinned catalog URLs, any changed method choices, inventory counts, source acknowledgments and regression fixtures. Inspect industry and tool assumptions before adopting new recommendations.
4. Rebuild, run both validation commands, compare with the clean export again and run representative briefs against the extracted folder. Publish the snapshot, manifest, routing and download together.

## Check an action

```bash
python3 scripts/gate_check.py path/to/action-record.json
```

A passing record returns `PASS` and exit code 0. A blocked record returns `BLOCK` and errors. The [field guide](../references/execution-gates.md) explains the v2 exposure field and migration. Check the original authorization and current account state separately.

## What remains a live test

Verify account identity with a known sample. Match a closed reporting window to client records. Test consent and success-event delivery, check available capacity and reconcile the budget. Stage only a specifically approved reversible change and read back its result. For recurring work, verify a scheduled run, persistent state and deduplication. Evaluate the business outcome only after enough volume and conversion lag. Offline checks cannot establish access, provider enforcement or sales performance.
