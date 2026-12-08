# 07 · Clean up safely

[Previous](06-configuration-drift.md) · [Home](../README.md) · [Next](08-reflect.md)

**Goal:** remove only the lab resources, preserve learning evidence and close out access. Save your results and record the current version before destruction. Historical sessions are separate from managed resources.

## 1. Disable protection and APPLY it separately

In `main.tf`, change the default of the shared `deletion_protection` variable from `true` to `false`. Both resource blocks already reference that variable. Ensure no environment or variable-file override sets it back to true.

```sh
terraform plan "-out=unprotect.tfplan"
```

Review that only intended protection changes are proposed, then run:

```sh
terraform apply "unprotect.tfplan"
```

**Stop and check:** confirm apply succeeded. Editing the file alone does not disable protection. This exact omission caused the author's first destruction plan to fail.

## 2. Destroy only the experiment resources

```sh
terraform plan -destroy "-out=cleanup.tfplan"
```

Confirm a successful exit (PowerShell: `$LASTEXITCODE`; Bash/zsh: `echo $?`, immediately after the plan). Expected: 0 to add, 0 to change, 2 to destroy. Never apply a failed plan. Review the actual resources; stop for anything unexpected.

```sh
terraform apply "cleanup.tfplan"
terraform state list
```

This is destructive. Verify empty managed state and check the Claude Console. The provider permanently archives the agent and deletes the environment; this does not imply session history was deleted. If cleanup fails, retain state and fix the error rather than removing resources from Terraform state.

## 3. Review sessions and cost before revoking credentials

In the [Claude Console](https://platform.claude.com/), select the test workspace and review Sessions. Match the lab sessions by title and time, inspect events, completion status and usage; record actual billed API cost in the notebook. Keep redacted evidence only. Decide whether to archive (retains history) or delete the lab sessions. If console controls are unavailable, use the documented [session operations](https://platform.claude.com/docs/en/managed-agents/session-operations) for the exact lab session IDs while your key is active. Do not delete unrelated sessions. Session deletion does not remove exported copies or other independent resources.

In console settings, open API Keys, locate the test workspace key and revoke/disable it if no longer needed. Confirm it is inactive. Do not revoke keys belonging to other applications.

## 4. Clear local credentials and temporary plans

Windows:

```powershell
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
Remove-Item Env:TF_VAR_organization_id -ErrorAction SilentlyContinue
Remove-Item Env:TF_VAR_workspace_id -ErrorAction SilentlyContinue
Test-Path Env:ANTHROPIC_API_KEY
Test-Path Env:TF_VAR_organization_id
Test-Path Env:TF_VAR_workspace_id
Get-ChildItem -File -Filter "*.tfplan"
```

Expected: False three times. After reviewing the file list and confirming cleanup, remove only the lab plans with `Get-ChildItem -File -Filter "*.tfplan" | Remove-Item`. Run `deactivate` if activated; close PowerShell.

macOS:

```bash
unset ANTHROPIC_API_KEY TF_VAR_organization_id TF_VAR_workspace_id
ls -l *.tfplan
```

After reviewing the list and confirming cleanup, remove only the lab plans with `rm -i -- *.tfplan` (if any). Run `deactivate` if activated; close the terminal.

Keep state private until cleanup is verified and retention needs are satisfied. Do not commit state/backups, raw logs or keys. Restore `deletion_protection` default to true and copy baseline instructions back to `instructions.md` for a fresh lab; do not apply again unless intentionally starting a new experiment.

**Stop and check:** resources removed, session retention reviewed, key disposition recorded, credentials cleared, actual cost and time recorded. If any remain pending, record them honestly.
