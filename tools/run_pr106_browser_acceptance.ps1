param(
  [string]$ExpectedSha = "a25d466e470e2f9067701227f44ea224a70b10f9"
)
$ErrorActionPreference = "Stop"
$repo = "https://github.com/ryoita027-glitch/gray-crown.git"
$root = Join-Path $PSScriptRoot ".."
$root = (Resolve-Path $root).Path
Set-Location $root
$evidence = Join-Path $root "prototype_artifacts/pr106_acceptance_$(Get-Date -Format yyyyMMdd_HHmmss)"
New-Item -ItemType Directory -Force -Path $evidence | Out-Null
Start-Transcript -Path (Join-Path $evidence "transcript.txt") -Force
try {
  $actual = (git rev-parse HEAD).Trim()
  if ($actual -ne $ExpectedSha) { throw "SHA mismatch. Expected $ExpectedSha; got $actual. Stop and update the evidence plan." }
  "SOURCE_SHA=$actual" | Set-Content (Join-Path $evidence "source.txt")
  node --version 2>&1 | Tee-Object (Join-Path $evidence "node.txt")
  npm --version 2>&1 | Tee-Object (Join-Path $evidence "npm.txt")
  python --version 2>&1 | Tee-Object (Join-Path $evidence "python.txt")
  python -m playwright --version 2>&1 | Tee-Object (Join-Path $evidence "playwright.txt")
  $commands = @(
    @("npm","run","check"),
    @("npm","run","verify:release"),
    @("npm","run","build:play"),
    @("npm","run","build:single"),
    @("npm","run","release:browser-e2e"),
    @("npm","run","three-route-browser-test")
  )
  foreach ($c in $commands) {
    $label = ($c -join "_").Replace(":","_")
    "===== $($c -join ' ') ====="
    & $c[0] $c[1..($c.Count-1)] 2>&1 | Tee-Object (Join-Path $evidence "$label.log")
    if ($LASTEXITCODE -ne 0) { throw "FAILED: $($c -join ' ') exit=$LASTEXITCODE" }
  }
  Copy-Item (Join-Path $root "prototype_artifacts/player_distribution_e2e") (Join-Path $evidence "player_distribution_e2e") -Recurse -Force
  git rev-parse HEAD | Set-Content (Join-Path $evidence "final_sha.txt")
  "TECHNICAL E2E PASS. Human play checkpoints remain separate; complete the documented manual route and Save/Continue test before acceptance."
} finally {
  Stop-Transcript
}
