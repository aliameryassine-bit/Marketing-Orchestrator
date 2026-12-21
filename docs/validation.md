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
| [Integration](../tools/test_integration.py) | 11 test methods. Exercise the reader from a checkout and an extracted release, every catalog entry and sequence, resource digests, missing or modified files, path safety and repeatable packaging. |
| [Release](../tools/verify_package.py) | Reconstruct the expected package offline. Compare every member and byte, check local Markdown file targets in source and release, then run the integration suite. Remote URLs and fragment anchors require separate review. |

The tests verify route definitions and resources. They do not measure how often a model chooses the right route from unrestricted natural language. The [scenario checks](../references/scenario-checks.md) cover 12 additional walkthroughs and live pilot criteria.

## Inspect or rebuild

```bash
python3 scripts/playbook.py --check
python3 scripts/playbook.py --route search-visibility
python3 scripts/playbook.py ai-seo references/prompt-portfolio.md
python3 tools/build_package.py
python3 tools/verify_package.py
```

The [build script](../tools/build_package.py) packages an explicit runtime file list, verifies the [snapshot](../references/corey.zip) against the [manifest](../references/corey-manifest.json), expands the 425 imported files and localizes the playbook links. It writes one skill folder with 440 files, stable order and fixed timestamps. Content checks compare decompressed bytes so compression-library differences do not invalidate a good release.

The reader resolves a named method or sequence and checks each resource against the manifest. In a checkout it reads the ZIP without extracting it. In a standalone installation it reads local files. When an expanded directory exists it takes precedence. Remove or refresh any stale manual extraction before testing a new snapshot.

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
