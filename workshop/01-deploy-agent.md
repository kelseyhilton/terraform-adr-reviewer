# 00 · Getting started

[Workshop home](../README.md) · [Next: Deploy](01-deploy-agent.md)

**Goal:** prepare a local environment without creating cloud resources. Choose one shell and keep it open throughout. All subsequent commands run from the repository root.

## Windows (PowerShell)

Check installed tools:

```powershell
winget --version
git --version
terraform version
python --version
```

Install only missing tools:

```powershell
winget install --id Git.Git --exact
winget install --id Hashicorp.Terraform --exact
winget install --id Python.Python.3.12 --exact
```

Reopen PowerShell and verify versions. Extract the ZIP or clone the repository; navigate into the folder containing `main.tf`. For example, if extracted into your Projects folder:

```powershell
cd "$HOME\Projects\adr-reviewer"
Get-ChildItem -Force
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip show anthropic
```

If activation is blocked, do not weaken machine-wide execution policy. Use `.\.venv\Scripts\python.exe` instead of `python` for all remaining commands, including pip installation.

## macOS (Bash or zsh)

Check `git --version`, `terraform version` and `python3 --version`. If missing, install via official installers or [Homebrew](https://brew.sh/):

```bash
brew install git python@3.12
brew tap hashicorp/tap
brew install hashicorp/tap/terraform
```

Extract or clone the repository, then open its root. Example:

```bash
cd ~/Projects/adr-reviewer
ls -la
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip show anthropic
```

If using an existing compatible Python installation, use its executable in place of `python3.12`. Official installers: [Terraform](https://developer.hashicorp.com/terraform/install), [Python](https://www.python.org/downloads/), [Git](https://git-scm.com/downloads).

## Account setup (both)

Sign in to the [Claude Platform Console](https://platform.claude.com/), configure API billing, confirm Managed Agents access and create a dedicated test workspace. Locate its organization and workspace IDs and create a developer API key for that workspace. Store the key securely; never share it with your tutor. An ordinary Claude chat subscription does not substitute for API access. No `ant` CLI is required for this lab.

## Stop and check

Terraform must be 1.11 or newer; Python 3.12 is recommended. Verify that the pinned SDK installed, the root contains `main.tf`, `review.py` and `instructions/`, and billing and workspace access are ready. If extracting from ZIP, run `git init` if not already a Git repository. Do not initialize inside an unrelated repository.

**Reflect:** What setup friction would a colleague encounter? Record prerequisite time separately from active experiment time in the [notebook](../experiment-notes.md). Start the experiment clock after this checkpoint.
