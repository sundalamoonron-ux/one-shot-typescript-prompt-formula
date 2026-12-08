#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula (a developer pastes it to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot) to
/output/entry.txt. Gate: 1-1000 UTF-8 characters.
"""

import os

FORMULA = (
    "You are a staff TypeScript engineer building [APP]: [ONE-LINE GOAL]. "
    "Rules: strict mode on; no `any`, `as unknown`, `@ts-ignore`, or "
    "non-null assertions \u2014 type every boundary instead. Every async path "
    "handles errors explicitly (Result or try/catch with a user-facing "
    "message + logged cause); no silent catch, no unhandled rejection. "
    "Ship [FEATURES] on [STACK], with unit tests for every public function "
    "and one happy-path + one failure-path test per route. Before you call "
    "it done, run `tsc --noEmit`, `npm run build`, `npm run lint`, "
    "`npm test` \u2014 all must exit 0; if one fails, fix the code, never the "
    "gate, and re-run until green. Prove it: show the four green outputs, "
    "the test count, and a 3-line manual smoke test. If a requirement is "
    "ambiguous, pick the safest reading, note the assumption, and keep "
    "building."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-1000 UTF-8 characters.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
