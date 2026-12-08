# 01 · Deploy the baseline agent

[Previous](00-getting-started.md) · [Home](../README.md) · [Next](02-baseline-evaluation.md)

**Goal:** translate version-controlled instructions into deployed resources. Read `main.tf` and `instructions/v1.md` before running commands. Terraform references the Markdown file directly; it also defines the model, tool configuration and sandbox.

## Configure temporary credentials

Windows:

```powershell
$secureKey = Read-Host "Test workspace API key" -AsSecureString
$env:ANTHROPIC_API_KEY = [System.Net.NetworkCredential]::new("", $secureKey).Password
Remove-Variable secureKey
$env:TF_VAR_organization_id = "YOUR_ORG_ID"
$env:TF_VAR_workspace_id = "YOUR_WORKSPACE_ID"
Test-Path Env:ANTHROPIC_API_KEY
Test-Path Env:TF_VAR_organization_id
Test-Path Env:TF_VAR_workspace_id
Copy-Item .\instructions\v1.md .\instructions.md -Force
```

macOS (Bash/zsh):

```bash
printf 'Test workspace API key: '
stty -echo
IFS= read -r ANTHROPIC_API_KEY
stty echo; printf '\n'
export ANTHROPIC_API_KEY
export TF_VAR_organization_id='YOUR_ORG_ID'
export TF_VAR_workspace_id='YOUR_WORKSPACE_ID'
cp instructions/v1.md instructions.md
```

Replace placeholders locally. If interrupted during hidden input, run `stty echo`. Never print the key. These variables are process-scoped. Keep deletion protection at its default true.

## Initialize and preview (both shells)

```sh
terraform init
terraform fmt
terraform validate
terraform plan "-out=create.tfplan"
```

Run commands individually; stop on any error. `init` installs the provider, `validate` checks configuration, and `plan` previews changes. Review the workspace warning and confirm the intended organization and workspace. Expected plan: **2 to add, 0 to change, 0 to destroy**. Quoting the entire `-out` argument resolved a PowerShell error in the original experiment.

## Stop and check before applying

Only proceed with a successful plan containing the intended agent and sandbox. Applying a saved plan does not ask again for approval.

```sh
terraform apply "create.tfplan"
terraform plan
terraform output -raw agent_version
```

Expected: two resources added, then a no-change plan. Confirm resources in the console. Record the actual version and keep it private alongside session IDs if needed. Commit the baseline source (not credentials/state/plan files):

```sh
git add main.tf instructions.md instructions examples sample-adr.md review.py requirements.txt .gitignore README.md workshop experiment-notes.md AI-GUIDE.md findings.md troubleshooting.md .terraform.lock.hcl
git diff --cached
git commit -m "Create ADR reviewer baseline"
```

If Git asks for your name/email, configure those locally or defer committing; deployment does not require Git authentication.

**Reflect:** What does the plan tell you that a Git diff cannot? Capture a cropped, redacted plan screenshot. Do not share the saved plan itself.
