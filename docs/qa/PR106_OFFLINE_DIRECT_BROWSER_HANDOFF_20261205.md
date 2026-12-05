# PR106 offline browser acceptance handoff — 2026-12-05

Preserve the official PNGs and offline HTML byte-for-byte.
Target: dist/Graygrow_PR106_20261108_Offline.html
Artifact commit: 47ae2f670e22b2a68882850e48805749d6c383a2
Embedded source baseline in the HTML header: 034fa16de883f8567cb060b459800e499abbd34b
This is a delivery preview, not release acceptance.

## Run in a browser-capable checkout

Use Google Antigravity or another environment with this checkout, Python Playwright and Chromium:

    git fetch origin
    git checkout qa/pr106-offline-direct-browser-runner-20261205
    python -m pip show playwright
    python -c "from playwright.sync_api import sync_playwright; print('Playwright OK')"
    which chromium || which chromium-browser || which google-chrome
    python tests/browser_pr106_offline_direct_e2e.py

For a nonstandard Chromium path:

    CHROMIUM_EXECUTABLE=/absolute/path/to/chromium python tests/browser_pr106_offline_direct_e2e.py

The runner opens the exact HTML as file://, captures screenshots, starts a new game, uses visible Save, reloads, uses visible Continue, verifies schema 23 and exact map/coordinates/story restoration, and checks ordinary keyboard movement. It records JavaScript errors and failed requests. It does not open Developer Mode or mutate state through internal game APIs.

Output: artifacts/pr106-offline-direct/result.json and PNG screenshots.

## Still required before acceptance

1. Play the village opening normally and make the voluntary appointment choice.
2. Walk village → road, trigger the first wolf encounter naturally, complete combat using visible battle actions, and capture a battle screenshot.
3. Enter the old fort; approach the iron gate from the intended side; verify both levers, the closed-gate state, and the north passage remaining blocked until the boss is defeated.
4. Save in a normal controllable location, reload, use Continue, and verify map, coordinates, party, inventory, story flags, switches and defeated-boss state.
5. Record exact artifact SHA, Chromium version, screenshots, console errors, failed requests and route result.

Do not use Developer Mode, direct GC.State mutation, injected flags or synthetic victory to claim player-facing acceptance. If Chromium cannot launch, record the exact executable error and move this same checkout and artifact to a browser-capable environment instead of repeating the same failed launch.
