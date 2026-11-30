# Deslop Engineering

Version 0.1.2 is a trial revision of the portable, instruction-only workflow. Use it for architecture audit, planning, authorized refactoring, review or acceptance. The analyzer remains optional and has version-specific language coverage. Reports state the scope of evidence and separate supported scenarios from hypothetical states.

## Install a pinned user copy

Use the skill directory under `skills/deslop-engineering` from a reviewed full Git SHA. Export it from that revision with Git so local edits cannot enter the package. Install only that directory under `$HOME/.agents/skills` for Codex user scope. The repository keeps authoring files under `skills/` and the installed folder must be named `deslop-engineering`. Add a plain `REVISION` file containing the full source SHA. Example from this repository in PowerShell, replacing the SHA first.

```powershell
$revision = '<full implementation SHA>'
$stage = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$destination = Join-Path $HOME '.agents/skills/deslop-engineering'
if (Test-Path -LiteralPath $destination) { throw 'An installed copy already exists.' }
New-Item -ItemType Directory -Path $stage | Out-Null
$archive = Join-Path $stage 'skill.zip'
git archive --format=zip --output=$archive $revision skills/deslop-engineering
if ($LASTEXITCODE) { throw 'Git archive failed.' }
Expand-Archive -LiteralPath $archive -DestinationPath $stage
$source = Join-Path $stage 'skills/deslop-engineering'
New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
Copy-Item -LiteralPath $source -Destination $destination -Recurse
Set-Content -LiteralPath (Join-Path $destination 'REVISION') -Value $revision -Encoding ascii
```

Verify the version in SKILL.md and full SHA in REVISION. Compare relative paths and SHA-256 of every installed file except REVISION against a fresh export of the same commit. Open a new Codex chat in a separate target checkout and select `$deslop-engineering`. Restart Codex if discovery is stale. Use the report to confirm the skill revision, repository SHA and scope. The [Codex skill hosting guide](https://learn.chatgpt.com/docs/build-skills#where-to-save-skills) describes user and repository scopes.

To update, finish the current trial series and move only the installed deslop-engineering directory to a backup outside skill discovery paths. Repeat installation and verification for the new SHA. To restore an earlier version, repeat the Git export and verify the manifest and revision from this table. To uninstall, remove only that directory and refresh discovery.

| Version | Export revision |
| --- | --- |
| 0.1.0 | `abb05a27228d6011a4d6a287ebe192c24c7332f7` |
| 0.1.1 | `5dd601753afbf86735b5ca4d7aece05d938f5d07` |

## Use

- `$deslop-engineering audit this repository at HEAD. Focus on job recovery.`
- `$deslop-engineering plan a smaller interface for the importer while preserving historical files.`
- `$deslop-engineering refactor the importer within the agreed plan and verify compatibility.`
- `$deslop-engineering review the candidate diff against the baseline.`
- `$deslop-engineering accept this exact candidate under the agreed release criteria.`

Acceptance ties verdicts to applicable gates and reproducible evidence. An independent reviewer can use the evidence index and source revision to verify the claims. See the [synthetic trial protocol](../../evals/README.md) and [version history](CHANGELOG.md). Evaluate feedback on its generality, reproduce methodology regressions with synthetic cases, and release a new pinned version after verification.

Format and authoring references include the [Agent Skills specification](https://agentskills.io/specification) and [authoring practices](https://agentskills.io/skill-creation/best-practices).
