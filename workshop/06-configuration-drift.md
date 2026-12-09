# 06 · Detect configuration drift

[Previous](05-challenge-assumptions.md) · [Home](../README.md) · [Next](07-cleanup.md)

**Goal:** demonstrate the difference between tracking source files and reconciling deployed resources.

```sh
terraform plan
terraform output -raw agent_version
git diff -- main.tf instructions.md
```

Record the current version and confirm a no-change Terraform plan. Git may already show the intentional V2 source edits; record that baseline.

In the Claude Console, select only your lab agent and edit its description to `Temporary description for configuration drift experiment.` Save it. Do not change instructions, model or files. If console editing is unavailable, record this exercise as skipped rather than improvising an unverified API mutation.

```sh
git diff -- main.tf instructions.md
terraform plan "-out=drift.tfplan"
```

**Stop and check:** the Git diff should be unchanged from before the manual edit. Terraform should detect the changed description and propose restoring the original. Metadata such as version and updated timestamp may also appear; these may be computed rather than writable. Expect only the intended agent update. Capture redacted evidence.

```sh
terraform apply "drift.tfplan"
terraform plan
terraform output -raw agent_version
```

Confirm the original description in the console and record the resulting version. In the author's experiment, restoration created a new version rather than returning the current version number to an older value.

**Reflect:** Does a version increment necessarily mean a behavioral change? How would consumers pin versions and review changes in a shared deployment? Git can support custom drift checks, but a repository by itself does not query remote resources.
