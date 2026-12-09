# 03 · Change the agent's working assumptions

[Previous](02-baseline-evaluation.md) · [Home](../README.md) · [Next](04-compare-behavior.md)

**Goal:** preview and deploy a behavior-related configuration change without replacing infrastructure. The revised instructions emphasize simplicity, operational maturity, total ownership cost, evidence and reversible decisions, while allowing justified complexity.

Windows:

```powershell
git checkout -b improve-review-criteria
Copy-Item .\instructions\v2.md .\instructions.md -Force
Get-Content .\instructions.md
```

macOS:

```bash
git checkout -b improve-review-criteria
cp instructions/v2.md instructions.md
cat instructions.md
```

If you deferred Git commits, skip branch creation. Both shells:

```sh
git diff -- instructions.md
terraform plan "-out=update.tfplan"
```

**Stop and check:** Git shows the source change; Terraform should propose an in-place agent update, with the sandbox unchanged. Expected: 0 to add, 1 to change, 0 to destroy. Do not apply unexpected replacements or deletions. Capture a sanitized diff or screenshot.

```sh
terraform apply "update.tfplan"
terraform plan
```

Windows: `$V2 = terraform output -raw agent_version` then `$V2`.

macOS: `V2=$(terraform output -raw agent_version)` then `printf '%s\n' "$V2"`.

Record the actual version, expected to differ from V1. If resuming in another shell, restore the recorded numeric V1/V2 variables and credentials; do not derive V1 from the current output after updating.

**Reflect:** What would a reviewer need to approve this change? What can the plan prove, and what requires behavioral evaluation?
