# PR #106 browser acceptance handoff (2026-12-15)

## Purpose

Run the actual current PR #106 checkout in Chromium outside the restricted ChatGPT execution environment. This is a QA handoff, not an acceptance result. Do not merge PR #106 or alter `main`, PR #98, approved character art, or the offline delivery artifact during this procedure.

## Immutable starting point checked on 2026-12-15

- Repository: `ryoita027-glitch/gray-crown`
- PR: [#106](https://github.com/ryoita027-glitch/gray-crown/pull/106)
- PR head at handoff creation: `a25d466e470e2f9067701227f44ea224a70b10f9`
- PR base: `main` at `d689aabb5146c9f45466a4f74f397e664c08fb4f`
- PR state: open, Draft; GitHub reported mergeable=true at inspection, which is not QA acceptance.
- PR #98 remains frozen and non-mergeable.
- Existing fixed offline preview: [Graygrow_PR106_20261108_Offline.html](https://github.com/ryoita027-glitch/gray-crown/blob/47ae2f670e22b2a68882850e48805749d6c383a2/dist/Graygrow_PR106_20261108_Offline.html). It is built from the older 2026-11-08 source SHA `034fa16de883f8567cb060b459800e499abbd34b`; do not present it as the current PR build.

If PR #106 has advanced beyond the immutable SHA above, stop and record the new head SHA. Rebuild and retest that new exact SHA rather than silently using stale results.

## Environment

Use Google Antigravity's local project terminal on a machine with a desktop Chromium-capable environment. No paid service, paid API, paid GitHub Actions, or external subscription is required.

PowerShell:

```powershell
git clone https://github.com/ryoita027-glitch/gray-crown.git
Set-Location gray-crown
git fetch origin pull/106/head:refs/remotes/origin/pr-106-head
git checkout --detach a25d466e470e2f9067701227f44ea224a70b10f9
if ((git rev-parse HEAD).Trim() -ne "a25d466e470e2f9067701227f44ea224a70b10f9") { throw "Wrong PR #106 SHA; stop and reconcile." }

node --version
npm --version
python --version
npm install --no-audit --no-fund
python -m pip install -r requirements-ci.txt
python -m playwright install chromium
```

If the machine already has the required packages and Chromium, do not reinstall them. Record versions and installation errors. Do not work around a failure by skipping browser tests.

## Run the exact-checkout tests

```powershell
npm run check
if ($LASTEXITCODE -ne 0) { throw "npm run check failed" }

npm run verify:release
if ($LASTEXITCODE -ne 0) { throw "release integrity/rights verification failed" }

npm run release:browser-e2e
if ($LASTEXITCODE -ne 0) { throw "real Chromium release E2E failed" }
```

The PR's `npm run check` includes syntax, Node tests (including `tests/cave_gate_chokepoint.test.js`), and browser E2E scripts. The release browser E2E builds both the ZIP and one-file HTML from this exact checkout, launches Playwright Chromium on real `file://` origins, starts New Game, checks the four hero sheets, exercises movement/dialogue and Save/Continue/portable-save transfer, checks failed resources and JavaScript errors, and captures screenshots. Expected output directory:

`prototype_artifacts/player_distribution_e2e/`

Preserve `results.json`, all PNG screenshots, command output, and the exact `git rev-parse HEAD`. Do not call a mocked Canvas or DOM-only test a browser screenshot.

## Required human-controlled play acceptance

After the automated suite, open the freshly generated `dist/GrayCrown_起動.html` in Chromium (not the old 2026-11-08 artifact) and capture visible screenshots at each checkpoint:

1. Title screen and New Game.
2. Lyune village: move with keyboard, inspect at least one object/NPC, enter and advance dialogue.
3. Road: walk the actual route, interact with the sign and merchant; confirm no invisible wall, dead end, or repeated one-time event.
4. First encounter: enter battle through normal play, select actions, complete a win and a loss/retry if practical; confirm hero and enemy art load, no blank sprites, no stuck input, and rewards are granted once.
5. Old fort: approach the iron gate from the south. With zero or one lever active, verify the north/boss side cannot be bypassed. Activate both levers, verify the gate opens. Defeat the boss and verify the north exit becomes reachable only after the victory condition.
6. Save in the fort after a meaningful state change. Close every game tab, reopen the same generated HTML, choose Continue, and verify map, coordinates, gate/lever state, boss state, party HP/MP, inventory, journal and story stage.
7. Continue from the save to the royal city if the current playable scenario permits it. Capture the actual city screen and verify arrival/dialogue.
8. Repeat a save/reload after the boss or at the next stable checkpoint. Check browser console errors and failed network/resource requests (a true offline build should not require remote assets).

Use the game's real controls and UI. Do not use Dev Mode, direct state mutation, test harness helpers, or localStorage editing to manufacture a pass. Record steps that cannot be reached as blocked, not passed.

## Offline bundle integrity note

The fixed 2026-11-08 HTML was fetched from GitHub during the 2026-12-15 inspection. It contains 43 inline script tags and 44 PNG data URIs, with no external HTTP(S) src/href. The earlier claim that strings such as `assets/characters/karen/karen_idle.png` prove a missing image is incorrect: the HTML contains an inline `window.__GC_INLINE_ASSETS__` map and a path-rewriting shim that maps these dynamic paths to data URIs. This static inspection does not prove that every runtime image resolves; the Chromium test must confirm that.

The freshly generated build from the current PR head is authoritative for this run. Do not overwrite or replace the older delivery artifact or any approved source PNG.

## Evidence package and decision

Save an evidence folder containing:

- exact source SHA and date/time;
- Node, npm, Python and Chromium versions;
- full stdout/stderr for every command and exit code;
- `prototype_artifacts/player_distribution_e2e/results.json`;
- original screenshots (not edited composites);
- console errors and failed resource URLs;
- a short checkpoint log for road, battle, gate, boss, Save/Continue and royal city.

Decision rules:

- **PASS (technical)** only if all exact-SHA checks and real Chromium release E2E pass.
- **PASS (play acceptance)** only if the human checkpoints above are completed with screenshots and Save/Continue restores the real game state.
- Otherwise mark the specific checkpoint **FAIL**, **BLOCKED**, or **NOT TESTED**. A Node PASS, standalone DOM test, source screenshot, GitHub mergeable flag, or old artifact inspection is not play acceptance.
- Keep PR #106 Draft and do not merge to `main` until the full acceptance evidence has been reviewed.


## One-command evidence runner

The QA branch also contains `tools/run_pr106_browser_acceptance.ps1`. From the repository root in PowerShell, run:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_pr106_browser_acceptance.ps1
```

The runner refuses to proceed if `git rev-parse HEAD` differs from the pinned PR head SHA. It records tool versions, runs `npm run check`, `npm run verify:release`, both release builds, `npm run release:browser-e2e`, and `npm run three-route-browser-test`; it stops on the first non-zero exit and stores logs plus the browser E2E evidence under a timestamped `prototype_artifacts/pr106_acceptance_*` directory. It does not merge, push, or alter approved art.

This runner is a convenience wrapper, not proof that it has been executed. The manual human-controlled route and Save/Continue checkpoints above remain mandatory.


## Execution blocker observed on 2026-12-15

The current ChatGPT execution container has `/usr/bin/chromium`, but a headless Chromium smoke launch using a local `data:` page did not complete within 20 seconds and was terminated by the command timeout. A direct `curl` attempt to retrieve the GitHub-hosted HTML failed before transfer with `curl: (6) Could not resolve host: raw.githubusercontent.com`. This separates the two blockers: Chromium launch is timing out in this runtime, while repository-file transfer over the container's network fails at DNS resolution. The GitHub connector can read the repository text, but that does not place the bytes in the browser container. Do not retry the same Chromium command here; use the Antigravity desktop environment and the pinned-SHA runner above. No actual game screenshot or Save/Continue result was produced in this run.
