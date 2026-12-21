# Contributing

Useful contributions make the workflow clearer, more accurate or easier to verify. Keep changes focused and explain the practical problem they solve.

Before submitting a contribution:

1. Read [SKILL.md](SKILL.md) and the reference for the affected workstream.
2. Separate observed facts, proposed behavior and assumptions.
3. Keep provider capabilities conditional unless supported by current evidence.
4. Use fictional examples. Remove credentials, customer data and client-specific assets.
5. Run `python3 scripts/test_gate_check.py` when changing the checker or its documented behavior.
6. Add a meaningful regression case for a concrete behavior change.
7. State what was tested and what still requires live account validation.

Keep the agent entry point concise. Put detailed procedures in `references/` and human-facing explanation in `docs/`. Do not add a dependency or connector simply because it is available.

Report bugs with the expected behavior, observed result and a minimal sanitized example. Do not post passwords, tokens or private account data in an issue.

Run `python3 tools/build_package.py` after runtime changes, then `python3 tools/verify_package.py`. Follow the [snapshot update procedure](docs/validation.md) for imported methods. Preserve all [third-party licenses](THIRD_PARTY_NOTICES.md).

The original orchestrator material has no general open-source license grant. Coordinate licensing and reuse questions with the repository owner before submitting material that requires new rights or redistribution terms.
