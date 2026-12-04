# PR #106 — exact-SHA browser acceptance handoff (2026-12-04)

## Verified GitHub state

Checked through the connected GitHub account on 2026-12-04:

- PR #106: open, Draft, not merged; current head `a25d466e470e2f9067701227f44ea224a70b10f9`.
- PR #106 head tree: `3367be38e6adb152ee53682d863586eb724af129`.
- PR #98: open, Draft, `mergeable=false`; do not merge.
- Repository default branch: `main`. The PR description reports main at `d689aabb5146c9f45466a4f74f397e664c08fb4f`; re-read its current SHA before any integration decision.
- Current PR #106 builder exists: `tools/build_standalone_html.py`, blob `ac2ef282bafc242f6d1185b5ed058a41cd940eb1`.
- Current gate test exists: `tests/cave_gate_chokepoint.test.js`, blob `94303f50c3bd96af27a27bf9c72c6da15aff9674`.
- Current `package.json` blob: `42ea7bd98facb53e6ab89b687cafc800b92870c4`; `npm run check` includes hygiene, authority, Python/JS syntax, all Node tests, and browser suites.
- The historical standalone artifact at `dist/Graygrow_PR106_20261108_Offline.html` was fetched from GitHub at artifact commit `47ae2f670e22b2a68882850e48805749d6c383a2`; its embedded source header says `034fa16de883f8567cb060b459800e499abbd34b`. It is therefore NOT an acceptance build for current PR head `a25d466e470e2f9067701227f44ea224a70b10f9`. Rebuild from the pinned current PR source; do not test the historical file.
- No browser acceptance, screenshots, or Save/Continue pass is claimed by this handoff.

## Run in the connected Antigravity workspace

Use a clean workspace with GitHub network access and a real Chromium/Chrome/Edge installation. Do not touch main or merge any PR.

```bash
git clone https://github.com/ryoita027-glitch/gray-crown.git
cd gray-crown
git fetch origin pull/106/head:refs/remotes/origin/pr-106
git checkout --detach a25d466e470e2f9067701227f44ea224a70b10f9
test "$(git rev-parse HEAD)" = "a25d466e470e2f9067701227f44ea224a70b10f9"
git status --short
node --version
npm --version
python --version
node --test tests/cave_gate_chokepoint.test.js
npm run check
```

Record each command's exit code and full output. `npm run check` invokes browser suites too; do not report it as passed if any suite fails, is skipped, or aborts before tests. Do not spend time repeatedly retrying a sandbox/browser socket denial. Preserve the exact error and switch to a machine where Chromium can launch.

If the PR head has moved, stop: fetch current PR #106 metadata, pin the new exact SHA, and repeat the complete checks. Never silently use a moving branch name as the tested identity.

## Rebuild and prove standalone provenance

```bash
python tools/build_standalone_html.py
git rev-parse HEAD
sha256sum dist/GrayCrown_起動.html
python - <<'PY'
from pathlib import Path
import re
p = Path("dist/GrayCrown_起動.html")
s = p.read_text(encoding="utf-8")
print("bytes", p.stat().st_size)
print("inline_scripts", len(re.findall(r"<script\\b", s, re.I)))
print("external_script_src", len(re.findall(r"<script\\b[^>]*\\bsrc\\s*=", s, re.I)))
print("external_stylesheet_href", len(re.findall(r"<link\\b[^>]*\\bhref\\s*=", s, re.I)))
print("external_asset_refs", len(re.findall(r"(?<!data:)assets/[\\w./+-]+\\.(?:png|jpe?g|webp|svg|wav|ogg)", s, re.I)))
assert len(re.findall(r"<script\\b[^>]*\\bsrc\\s*=", s, re.I)) == 0
assert len(re.findall(r"<link\\b[^>]*\\bhref\\s*=", s, re.I)) == 0
assert len(re.findall(r"(?<!data:)assets/[\\w./+-]+\\.(?:png|jpe?g|webp|svg|wav|ogg)", s, re.I)) == 0
PY
```

Record the exact source SHA, builder blob SHA, HTML SHA-256, byte count, inline script count and external-reference counts. The script above intentionally checks external dependencies; if any remain, stop before browser acceptance. Preserve all original PNGs; do not substitute generated or lower-quality assets.

## Real browser run

Serve the generated file over localhost to avoid file-origin storage restrictions:

```bash
python -m http.server 8765 --directory dist
```

Open `http://127.0.0.1:8765/GrayCrown_%E8%B5%B7%E5%8B%95.html` in the actual browser. Use the same generated HTML for all checks. Record browser version, viewport, URL, console errors and HTML SHA-256.

Capture unaltered browser screenshots (not mocked Canvas, DOM snapshots, or generated evidence frames) with these filenames:

1. `01-title.png` — title screen.
2. `02-ryune-party.png` — Ryune village, all four party members visible at native game scale.
3. `03-road-first-encounter.png` — road transition and first encounter.
4. `04-fort-gate-closed.png` — old fort approach, gate closed.
5. `05-fort-gate-open.png` — both levers activated; physically cross the gate.
6. `06-boss-victory.png` — boss encounter and victory.
7. `07-royal-city.png` — northern exit and royal city.
8. `08-save-continue.png` — save confirmation and restored progress after browser restart/reopen.

Controls: arrows/WASD to move; Enter/Space to interact; M for menu. Record exact steps and any blocked checkpoint. Do not fake a screenshot for a state that cannot be reached.

## Save / Continue acceptance

1. Start a new game and progress through the gate and boss to the royal-city checkpoint, or record the exact earliest blocker.
2. Save in-game.
3. Close the tab/browser and reopen the same localhost URL in the same browser profile.
4. Choose Continue/Load. Verify map, player position, party, story stage, both lever switches, boss-defeated state, inventory and schema 23.
5. Save again, restart/reopen, and load a second time. Verify no lost flags, reset gate, duplicate rewards, or repeated one-time events.
6. Preserve browser console/storage errors. If persistence fails under file://, localhost is the required path; do not weaken assertions.

## Evidence packet and verdict

Return the exact tested source SHA, HTML SHA-256, build byte count, all test exit codes and skipped counts, browser version/viewport, console errors, the eight real screenshots, Save/Continue restored-state observations, and reproducible defects.

Verdict stays **HOLD / NOT ACCEPTED** until same-SHA Node/check results, real browser interaction, screenshots, and two Save/Continue reloads are evidenced. A successful build, DOM/Canvas mock, Node PASS alone, or this handoff file is not browser acceptance. No main merge, no PR #98 change, and no duplicate gate-fix PR.
