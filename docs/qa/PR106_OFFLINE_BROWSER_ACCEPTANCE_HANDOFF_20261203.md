# PR106 Offline Build — Browser Acceptance Handoff

Date: 2026-12-03
Status: NOT ACCEPTED — browser execution and Save/Continue remain unverified.

## Immutable artifact under test
- Repository: ryoita027-glitch/gray-crown
- Artifact: `dist/Graygrow_PR106_20261108_Offline.html`
- Artifact commit: `47ae2f670e22b2a68882850e48805749d6c383a2`
- Source commit embedded in the HTML header: `034fa16de883f8567cb060b459800e499abbd34b`
- Connector retrieval on 2026-12-03 succeeded: UTF-8 payload length 1,587,745 characters; blob SHA `b4e9b3d6ec4bbe95308ba5708c5abdb35638f51f`.
- Header identifies this as an offline QA preview, not release acceptance.

## Execution boundary
- GitHub connector retrieval succeeded: repository/file acquisition is confirmed.
- Direct raw.githubusercontent.com retrieval from the isolated shell failed with DNS resolution error: `URLError: [Errno -3] Temporary failure in name resolution`.
- Chromium exists at `/usr/bin/chromium`, Node is v22.16.0, but the HTML bytes could not be transferred into that shell. Therefore no browser launch, input, gameplay, screenshot, or save test was performed.
- This is an execution-environment transfer failure, not evidence of a game defect or a successful browser run.

## Antigravity execution procedure
Use a local checkout with network access, or download the exact artifact from the GitHub URL above. Do not rebuild from another commit and do not modify the artifact or replace official PNGs.

1. Verify identity:
   `git fetch origin`
   `git show 47ae2f670e22b2a68882850e48805749d6c383a2:dist/Graygrow_PR106_20261108_Offline.html > /tmp/Graygrow_PR106_20261108_Offline.html`
   `sha256sum /tmp/Graygrow_PR106_20261108_Offline.html`
   Record SHA-256. The Git blob SHA listed above is not a SHA-256 digest.
2. Launch Chromium against that exact file with a fresh temporary profile. Record browser version, command, console errors, page errors, failed requests, and whether external requests occur.
3. Capture raw initial viewport and full-browser screenshots. Do not edit screenshots.
4. Exercise controls: start/new game; move in all four directions; enter/leave village and road; reach the old fort; approach the iron gate from the intended front; verify it cannot be bypassed while locked; operate each lever; verify gate transition; trigger and win the boss fight; reach the north exit toward the royal city.
5. Save at a reproducible checkpoint. Reload and choose Continue. Verify position, progression flags, inventory, party state, and gate/boss state. Repeat after browser restart if persistence is expected.
6. Run `npm run check` and `node --test tests/cave_gate_chokepoint.test.js` against the exact source revision represented by the artifact. Record full logs and exit codes; document any mismatch between artifact source and checkout.
7. Attach raw screenshots and evidence log. Every item must identify artifact commit and file SHA-256.

## Acceptance matrix
| Gate | Required evidence | Result |
|---|---|---|
| Exact artifact identity | commit + SHA-256 | PENDING |
| Chromium launch | version, command, console log | PENDING |
| Input and movement | raw screenshots/video + control log | PENDING |
| Village → road → old fort | route and transition evidence | PENDING |
| Iron gate / levers / boss | before-after screenshots and state log | PENDING |
| Royal city exit | in-game screenshot | PENDING |
| Save / reload / Continue | before-save and restored-state evidence | PENDING |
| Node tests / npm check | non-skipped logs and exit codes | PENDING |

No gate is passed by inference. If Chromium fails, preserve exact stderr and move this same artifact to a different real desktop/browser environment; do not repeatedly retry the same isolated shell. Do not merge PRs or change main as part of this handoff.
