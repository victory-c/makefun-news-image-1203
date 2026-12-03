# Validation record

## Artifact

- Title: The World in Brief — 3 December 2026
- Image: 1024 × 1024, RGB, PNG, 146,882 bytes.
- SHA-256: `2bc90b1e89b82a4f9cfaab9ad32733769ed1e3339ff5c8330cf9cbf21e56a7e9`.
- Rendered source snapshot: `6c51e4ad252a26f7ed7bd72eaca6ebdca9db4230`.
- Six standard-library regression tests pass. They exercise full PNG chunk parsing and CRCs, decompressed image size, dimensions and byte cap, clean output, permissions, reproducibility across hash seeds, unrelated working directories, all eight dated story labels, text bounds, text/text intersections, and text/illustration intersections.

## Real sandbox execution

`python3 -P -s verify_sandbox.py` ran the committed source twice using the kit's pinned Python image:

`python@sha256:d98cc29d3266e535dd9da1099688d9cb3ca4753813571e071763d17725460962`

Both runs exited 0 and produced the identical hash above. Observed times including container startup were 3.766 and 3.866 seconds. The 60-second timeout, 512 MB memory with no additional swap, one CPU, 64-PID limit, dropped capabilities, no-new-privileges, no network, and read-only container root were enabled. The archive was mounted at `/bot:ro`, with files 0444 and directories 0555. Only a newly empty `/output` mount was writable for result files. The process ran as 65534:65534, working directory `/`, through `env -i` with explicit PATH, TZ, LANG, PYTHONHASHSEED, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR. The effective command was `timeout 60 python3 -P -s /bot/main.py`. No packages were installed in that image. Each output directory contained only `entry.png`, mode 0644.

Host-side structured evidence from this run:
`$TMPDIR/news-sandbox-sxfet0yj/result.json`

The verification script deliberately leaves its read-only snapshot and output evidence in the session scratch directory; it does not delete history or rewrite commits.

## Browser and readability checks

Chromium was exercised headlessly against `preview.html`, at native 1024px and at a 300px thumbnail. The native screenshot's RGB pixels exactly match the emitted PNG. OCR was run against successive renders and thumbnails. It exposed an early icon/body collision, which was corrected; subsequent tests include illustration exclusion zones. The final thumbnail OCR recovers the date, Kyiv attack headline, record-strength climate headline, and Nepal toll. Smaller supporting text remains intended for full-size reading; no claim is made that every sentence is readable at 300px.

This harness exposes no image-viewing/vision tool. Screenshots were produced and checked programmatically and with OCR, but were not visually inspected by a vision model. No visual-review result is fabricated.

## Kit check and remaining wrapper work

The kit says there is no local news-image grader; `grade-local` is not applicable. Its pre-submit check passes competition-open, snapshot size, MIT SPDX license, and the Python root entrypoint. Repository visibility, creation time, pushed commits, metadata, and public-wallet ownership were also checked directly.

The requested check without `--transcripts` exits 1 on `transcripts_present`, because this competition requires recorded transcripts. All other transcript checks are skipped in that invocation. The user explicitly reserved bundling and submission for the wrapper after this session exits, so no bundle, login, registration, submission, payment, bet, or transfer was performed here. The wrapper must bundle the real recorded session and parent context, run check again with that bundle, fix any transcript-gate issue, and only then submit. A passing repository-only check is not represented as a fully passing submission gate.

README badges and referral link use the API-provided template and authenticated referral code. The repository carries `.makefun/owner.json`; its public address was checked against the existing credential record without printing any key. Git history is append-only.
