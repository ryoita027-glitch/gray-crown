# PR #106 — browser acceptance handoff (2026-12-04)

## Current source-of-truth snapshot

- PR #106 is still **open / Draft / not merged**.
- Current PR head observed on 2026-12-04: `a25d466e470e2f9067701227f44ea224a70b10f9`.
- `main` remains `d689aabb5146c9f45466a4f74f397e664c08fb4f`.
- PR #98 remains open / Draft / `mergeable=false`; do not merge it.
- The standalone file on this delivery branch is **not current with PR #106**. Its embedded header says source `c728c0180a9a4e47ff93c953464a4a0cd45015be`, while current PR #106 is `a25d466e470e2f9067701227f44ea224a70b10f9`. Do not use the older HTML as acceptance evidence for the current PR.
- The standalone builder exists at `tools/build_standalone_html.py` on the current PR head (blob `ac2ef282bafc242f6d1185b5ed058a41cd940eb1`). It embeds JS, CSS and assets into a one-file HTML.

## Exact Antigravity execution

Run this in the connected Antigravity workspace with the repository network access and a real Chromium browser. Do not merge or modify `main`.

```bash
git clone https://github.com/ryoita027-glitch/gray-crown.git
cd gray-crown
git fetch origin pull/106/head:refs/remotes/origin/pr-106
git checkout --detach a25d466e470e2f9067701227f44ea224a70b10f9
test "$(git rev-parse HEAD)" = "a25d466e470e2f9067701227f44ea224a70b10f9"
node --version
npm --version
python --version
node --test tests/cave_gate_chokepoint.test.js
npm run check
python tools/build_standalone_html.py
```

If the PR head has moved since this handoff was written, stop and record the new SHA; do not silently substitute it. Re-read the current PR #106 metadata and repeat all tests against that exact new SHA.

## Standalone provenance and integrity

After building:

```bash
git rev-parse HEAD
sha256sum dist/GrayCrown_起動.html
python - <<'PY'
from pathlib import Path
import re
p=Path('dist/GrayCrown_起動.html')
s=p.read_text(encoding='utf-8')
print('bytes',p.stat().st_size)
print('script_tags',len(re.findall(r'<script\\b',s,re.I)))
print('external_script_src',len(re.findall(r'<script[^>]+src=',s,re.I)))
print('external_stylesheet_href',len(re.findall(r'<link[^>]+href=',s,re.I)))
print('external_asset_refs',len(re.findall(r'(?<!data:)assets/[\\w./+-]+\\.(?:png|jpe?g|webp|svg|wav|ogg)',s,re.I)))
PY
```

Record the exact PR SHA, builder blob SHA, HTML SHA-256, byte count, script count, and external-reference counts. If the builder does not produce the expected standalone file or external references remain, stop before browser acceptance.

## Real-browser acceptance

Open the freshly generated `dist/GrayCrown_起動.html` in Chromium/Chrome/Edge. Do not test a different build or the stale 2026-11-08 file.

Controls in the game:
- Move: arrow keys / WASD
- Confirm / interact: Enter / Space
- Menu: M
- On-screen buttons include New Game, Continue, Save, Load and the mobile action control.

Capture actual browser screenshots (not Canvas mocks, DOM serialization, or generated evidence images) at:
1. Title screen.
2. Ryune village with the four-person party visible at native game scale.
3. Road transition and first encounter.
4. Old fort approach with the iron gate closed.
5. Both levers activated and gate physically traversable.
6. Boss encounter and victory.
7. Royal city after the north exit.
8. Save confirmation, then reload/Continue restoring the same progress.

At every checkpoint record the browser URL/file path, viewport, screenshot path, and console errors. Screenshots must be unaltered and tied to the same HTML SHA-256.

## Save/Continue test

1. Start a new game and progress to a stable checkpoint after the gate/boss sequence (or the earliest reproducible point if progression blocks).
2. Save using the in-game Save control.
3. Close and reopen the same standalone HTML in the same browser profile.
4. Choose Continue/Load and verify map, position, party, story stage, lever switches, boss-defeated state, inventory and schema 23 are restored.
5. Save again, reload once more, and verify no duplicated rewards, reset gate, lost flags, or repeated one-time events.
6. If file-origin storage prevents persistence, record the exact browser error and repeat only through a local static HTTP server on localhost; do not weaken the save assertions.

## Required result packet

Return:
- Exact tested source SHA and standalone HTML SHA-256.
- `npm run check` exit code and full summary, including skipped tests.
- Chromium version, launch method, viewport, and console errors.
- Eight real screenshots (or exact list of checkpoints blocked).
- Save/Continue observations and restored state.
- Defects with reproducible steps.

**Verdict is HOLD / NOT ACCEPTED** until all above evidence exists. Node PASS, Canvas/DOM mocks, build success, or this handoff document alone are not browser acceptance. No merge to `main` and no new duplicate PR.
