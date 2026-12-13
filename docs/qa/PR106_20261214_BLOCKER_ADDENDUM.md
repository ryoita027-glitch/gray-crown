# PR #106 QA blocker addendum — 2026-12-14

This addendum supersedes any assumption that the 2026-11-08 standalone HTML is already proven self-contained.

## Newer evidence from the 2026-12-13 run

The previous QA run inspected the downloaded HTML and reported:
- 1,587,745 HTML characters
- 43 inline scripts
- 44 image Data URIs
- no external JavaScript, CSS, or HTTP references
- **unresolved dynamic relative image paths remain in battle rendering**, including:
  - `assets/characters/${p.id}/${p.id}_idle.png`
  - `assets/characters/${p.id}/${p.id}_walk.png`
- the build-time shim that should rewrite these paths was absent from the generated HTML.

Therefore the 2026-11-08 HTML is not accepted as a reliable standalone release. Do not count it as a playable browser build until those dynamic image references are resolved and the battle scene is visually inspected.

The previous run also reported that Chromium failed to open even `about:blank` and timed out. The same launch command was not retried. This run's environment still has no browser/desktop-control tool, and the HTML could be fetched through GitHub but not transferred into a local browser-capable runtime. This is an execution-environment limitation, not evidence that the HTML itself failed to launch.

## Current PR candidate reference

The 2026-12-13 automation result identified PR #106 HEAD as:
`a25d466e470e2f9067701227f44ea224a70b10f9`

That commit was retrievable on 2026-12-14. Its commit message reports 427 Node tests, four independent sprite tests, release checks, and a standalone DOM/native Canvas scene with save/load, while explicitly stating that actual browser acceptance remains pending. Do not treat those claims as proof of real browser interaction.

## Required next execution

Use the browser-capable Windows / Google Antigravity environment and the existing acceptance package if still available there:
- `PR106_Antigravity_Acceptance_v12_CurrentHead_20261212.zip`
- `PR106_Antigravity_RunLatest_v11.ps1`
- `PR106_Antigravity_Browser_Acceptance_v11.ps1`
- `Verify-ManualAcceptance_v11.ps1`

The package was referenced by the previous run but is not present in this GitHub repository branch and was not available as a mounted file in this run. If it is absent in Antigravity, retrieve the current PR #106 checkout there and use the commands in `PR106_BROWSER_SAVE_HANDOFF_20261214.md`, updating the SHA to the then-current PR head.

Before gameplay acceptance:
1. Inspect the standalone builder and fix/verify dynamic character-image URL rewriting in a separate QA/build branch; preserve official source PNGs.
2. Rebuild from the exact current PR #106 head, recording its SHA and the generated HTML hash.
3. Open that exact output in Chromium and capture the battle scene to confirm all four protagonists/enemies render without broken images.
4. Complete the route, gate, battle, save, full browser restart, and Continue checks from the main handoff.

No PR was merged, no main change was made, and no browser pass is claimed by this addendum.
