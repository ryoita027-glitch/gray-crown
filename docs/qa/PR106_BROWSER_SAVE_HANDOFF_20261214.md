# PR #106 browser / Save-Continue acceptance handoff (2026-12-14)

## Verified source identities

- Offline single-file artifact commit: `47ae2f670e22b2a68882850e48805749d6c383a2`
- Artifact: `dist/Graygrow_PR106_20261108_Offline.html`
- Embedded artifact fetch succeeded through the GitHub connector on 2026-12-14; returned blob SHA: `b4e9b3d6ec4bbe95308ba5708c5abdb35638f51f`; base64 payload length: 2,285,931 characters.
- PR #106 test commit: `034fa16de883f8567cb060b459800e499abbd34b`
- `tests/cave_gate_chokepoint.test.js` exists at that test commit (blob `94303f50c3bd96af27a27bf9c72c6da15aff9674`).
- Repository main HEAD last-commit lookup on 2026-12-14 returned `d689aabb5146c9f45466a4f74f397e664c08fb4f`. This is not evidence that #106 is integrated.
- No push-triggered Actions run was returned for the artifact commit. No browser execution, game screenshot, Save/Continue proof, or full playthrough is claimed by this handoff.

## Run in the user's browser-capable Google Antigravity workspace

Do not modify the artifact, official PNGs, main, PR #98, or merge anything. Do not create another gameplay PR. Use a disposable checkout/worktree and preserve logs/screenshots.

### 1. Retrieve the exact artifact

```bash
git clone https://github.com/ryoita027-glitch/gray-crown.git gray-crown-pr106-qa
cd gray-crown-pr106-qa
git fetch origin 47ae2f670e22b2a68882850e48805749d6c383a2
git checkout --detach 47ae2f670e22b2a68882850e48805749d6c383a2
```

Confirm:
```bash
git rev-parse HEAD
git status --short
sha256sum dist/Graygrow_PR106_20261108_Offline.html
```
Record the SHA-256 output; do not confuse it with the Git commit or blob SHA above.

### 2. Execute the actual standalone HTML

Start a local static server from the checkout:
```bash
python -m http.server 8765
```
Open `http://127.0.0.1:8765/dist/Graygrow_PR106_20261108_Offline.html` in a real Chromium browser. If local Chromium is unavailable, use Antigravity's browser-capable runtime; do not count a source inspection or a different older build as a pass.

Capture screenshots of:
1. Initial title/menu screen.
2. New Game and the Ryune village player-visible screen.
3. Player moving in the village and entering the road.
4. Old fort gate before both levers (show that the north route is blocked).
5. Both levers activated and gate opened.
6. Boss encounter and victory.
7. North exit / royal city arrival.
8. Save UI/state, then a fresh reload and Continue restoring the same location, switches, defeated boss, and story state.

Use actual keyboard/mouse input. Record the exact URL, browser/version, OS, commit, screenshot filenames, and any console errors. Do not fake missing screens or infer results from static code.

### 3. Test Save/Continue and regression

- Save after meaningful progress (at minimum after both levers and after boss victory).
- Reload the page; choose Continue; confirm position/map, both lever switches, boss-defeated flag, inventory/story progression and route state persist.
- Also test a save made before the gate is opened, reload it, and confirm the gate remains closed until both levers are activated.
- Record whether the artifact uses browser storage and whether reload restores state. If the game provides an in-game save slot, test that rather than relying only on transient memory.

### 4. Run the non-skipped source checks separately

Use a separate worktree at the PR #106 test commit (not the artifact commit):
```bash
git worktree add --detach ../gray-crown-pr106-tests 034fa16de883f8567cb060b459800e499abbd34b
cd ../gray-crown-pr106-tests
npm ci
node --test tests/cave_gate_chokepoint.test.js
npm run check
```
Record Node/npm versions, full exit codes, skipped test count, and logs. If dependencies cannot install, record the exact error; do not call skipped tests a pass.

## Acceptance decision

PASS only when the exact artifact commit is executed in a real browser, all route/gate/boss interactions above are demonstrated, reload/Continue restores state, screenshots and logs are attached, and the PR #106 test commit passes the required non-skipped checks. Otherwise report the precise failed/unavailable step as NOT VERIFIED or FAIL. No main merge is authorized by this document.
