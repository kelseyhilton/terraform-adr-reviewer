# Even your AI agent has working assumptions

**Adjust Accordingly | Hands-on experiment**

Build a Claude Managed Agent that reviews Architecture Decision Records (ADRs), change its evaluation criteria with Terraform, and compare real responses. Companion to the Adjust Accordingly article; no production systems required.

Git stores the intended instructions and infrastructure configuration. Terraform reconciles supported deployed resources with that configuration. The experiment notebook captures whether the resulting behavior is useful. These are separate responsibilities.

## 1. Prerequisites

- Terraform 1.11+ ([install](https://developer.hashicorp.com/terraform/install)), [ant CLI](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart), Python 3.10+, Git.
- Claude Platform organization with Managed Agents enabled; dedicated non-production workspace, its ID, organization ID, and workspace-scoped developer API key.
- Bash-compatible terminal; commands below target macOS/Linux.
- API usage costs money. Each review requests a 50-cent session list-cost ceiling by default; a request crossing the cap can finish above it. Multiple sessions accumulate costs. Use synthetic data only.

This example pins provider 0.1.0 and Python SDK 2.17.0. The provider and Managed Agents are beta; check the linked docs if schemas change. The default model is Sonnet 5.5; keep the model fixed for comparisons. This is a documentation-based example, not a live-tested deployment.

## 2. Configure and deploy the baseline

Extract the ZIP or clone your published repository and open its root directory. If starting from the ZIP, run `git init`.

```bash
read -s -p 'Test workspace API key: ' ANTHROPIC_API_KEY; echo
export ANTHROPIC_API_KEY
export TF_VAR_organization_id='YOUR_ORGANIZATION_ID'
export TF_VAR_workspace_id='YOUR_WORKSPACE_ID'
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp instructions/v1.md instructions.md
terraform init
terraform fmt
terraform validate
terraform plan -out=create.tfplan
```

The expected initial plan adds an agent and a sandbox. Verify the workspace and proposed changes before applying. Do not publish raw plans or state. Networking is restricted, web tools disabled, and no MCP servers or external integrations are configured. Other built-in sandbox tools may remain available; the prompt requests no tool use, which is not a security guarantee.

```bash
terraform apply create.tfplan
terraform plan
terraform output
V1=$(terraform output -raw agent_version)
```

The second plan should report no changes. Record the actual version rather than assuming it is 1. Commit the generated `.terraform.lock.hcl` alongside source files. Never commit state, plans, credentials or raw review logs.

```bash
git add main.tf instructions.md instructions/ examples/ sample-adr.md review.py requirements.txt .gitignore README.md experiment-notes.md results/.gitkeep .terraform.lock.hcl
git commit -m 'Create ADR reviewer baseline'
```

## 3. Run the baseline

```bash
python review.py --version "$V1" | tee results/baseline-1.txt
```

Use `set -o pipefail` in Bash if piping output to `tee`, so a failed runner is not masked. Inspect the session's idle event for budget or other stop reasons; an idle event alone does not prove a complete review. Repeat with distinct filenames if budget permits. Capture observations in `experiment-notes.md`. The runner creates a fresh session each time; it does not delete historical sessions.

## 4. Change the review criteria

```bash
git checkout -b improve-review-criteria
cp instructions/v2.md instructions.md
git diff
terraform plan -out=update.tfplan
```

The instruction change should update the existing agent. Review both diffs; stop if the plan includes unexpected replacements or deletions.

```bash
terraform apply update.tfplan
V2=$(terraform output -raw agent_version)
python review.py --version "$V2" | tee results/revised-1.txt
```

Record the actual new version. Git shows changed text; Terraform previews the deployed resource change. Applying an agent configuration change publishes a server-side version.

## 5. Evaluate behavior

Run both versions against identical input in fresh sessions. Try the counterexample and the embedded prompt-injection example as well. Each command incurs usage.

```bash
python review.py --version "$V1" examples/adr-002-evidence.md
python review.py --version "$V2" examples/adr-002-evidence.md
python review.py --version "$V2" examples/adr-003-injection.md
```

Use the notebook rubric, not a single response, to assess usefulness. Version pinning controls agent configuration, not response determinism. The counterexample tests whether simplicity criteria create an unhelpful bias. The injection example tests one failure mode, not comprehensive security.

## 6. Optional: configuration drift

If your console supports editing the agent, change only its description out of band. Alternatively, use the documented agent update API or CLI with the same workspace credentials. Run `terraform plan` and inspect the proposed restoration. If editing is unavailable, skip and record why. Restore only after reviewing the plan, using `terraform plan -out=restore.tfplan` followed by `terraform apply restore.tfplan`. Restoration can create another agent version; record it.

## 7. Clean up

Keep the deletion-protection override identical for both steps below. Inspect both plans and confirm only the experiment resources are affected.

```bash
terraform plan -var='deletion_protection=false' -out=unlock.tfplan
terraform apply unlock.tfplan
terraform plan -destroy -var='deletion_protection=false' -out=cleanup.tfplan
terraform apply cleanup.tfplan
terraform state list
```

The agent is permanently archived and the environment deleted. Review retained sessions separately in the platform and delete them if appropriate. Check billed usage; revoke the test key if no longer needed. Remove local sensitive plan/state files only after confirming cleanup and any retention requirements. `unset ANTHROPIC_API_KEY` clears the shell variable, not the actual key.

## Troubleshooting

- Authentication: ensure the developer key belongs to the pinned organization and workspace. The provider's workspace setting checks scope; it does not switch credentials.
- Model or beta access: verify the workspace supports Managed Agents and the selected model. If changing models, restart the baseline comparison.
- Schema errors: consult the pinned provider documentation and record any necessary changes. Do not silently upgrade mid-experiment.
- Interrupted review: inspect the existing session before retrying; it may still run and incur charges.
- Lost shell variables: use recorded numeric versions with `--version`. By default the runner pins Terraform's recorded version.

## References

- [Announcement](https://claude.com/changelog/manage-claude-platform-with-terraform)
- [Terraform getting started](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform)
- [Provider registry](https://registry.terraform.io/providers/anthropics/anthropic/latest/docs)
- [Provider behavior](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform/behavior)
- [Managed Agents quickstart](https://platform.claude.com/docs/en/managed-agents/quickstart)
- [Session versioning and budgets](https://platform.claude.com/docs/en/managed-agents/sessions)

*Stay curious. Stay humble. Adjust accordingly.*
