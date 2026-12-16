# One-time GitHub set-up for the personal repository (IM1, IM4). Run it yourself after `gh auth login`:
#   powershell -File tools/setup-github.ps1 -Repo DevLa1th/<repo-name>
# It creates the labels and protects main. The board columns are made in the web UI (see docs/HUMAN_TODO.md, section G).
param([Parameter(Mandatory)][string]$Repo)

$labels = @(
  @('type:defect','d73a4a'), @('type:change','0e8a16'), @('type:feature','1d76db'), @('ai-assisted','5319e7'),
  @('sev:S1','b60205'), @('sev:S2','d93f0b'), @('sev:S3','fbca04'), @('sev:S4','c5def5'),
  @('prio:P1','b60205'), @('prio:P2','fbca04'), @('prio:P3','c5def5'), @('status:new','ededed')
)
foreach ($l in $labels) { gh label create $l[0] --color $l[1] --repo $Repo --force }

# Branch protection on main: PR with 1 approval from someone else, required checks, no bypass for admins.
$body = @'
{
  "required_status_checks": { "strict": true, "contexts": ["quality", "dependency-review", "pr-title"] },
  "enforce_admins": true,
  "required_pull_request_reviews": { "required_approving_review_count": 1, "dismiss_stale_reviews": true },
  "restrictions": null,
  "required_linear_history": true,
  "allow_force_pushes": false,
  "allow_deletions": false
}
'@
# Windows PowerShell 5.1 mangles text piped to a program, so the JSON goes through a UTF-8 file (no BOM).
$file = Join-Path ([IO.Path]::GetTempPath()) "protection.json"
[IO.File]::WriteAllText($file, $body, (New-Object Text.UTF8Encoding $false))
gh api -X PUT "repos/$Repo/branches/main/protection" --input $file | Out-Null
if ($LASTEXITCODE -ne 0) { throw "branch protection failed" }
gh api -X PATCH "repos/$Repo" -F allow_squash_merge=true -F allow_merge_commit=false -F allow_rebase_merge=false -F delete_branch_on_merge=true | Out-Null
if ($LASTEXITCODE -ne 0) { throw "merge settings failed" }
Write-Host "Labels and branch protection set on $Repo"
