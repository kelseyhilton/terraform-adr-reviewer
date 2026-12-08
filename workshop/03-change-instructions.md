# 02 · Establish a baseline

[Previous](01-deploy-agent.md) · [Home](../README.md) · [Next](03-change-instructions.md)

**Goal:** establish what the agent can do before making changes. Read `sample-adr.md`: an eight-engineer team proposes microservices without benchmarks or cost estimates. Predict what a useful review should address before seeing its response.

Windows:

```powershell
$V1 = terraform output -raw agent_version
$V1
python review.py --version "$V1" | Tee-Object -FilePath ".\results\baseline-1.txt"
$LASTEXITCODE
```

macOS:

```bash
V1=$(terraform output -raw agent_version)
printf '%s\n' "$V1"
set -o pipefail
python review.py --version "$V1" | tee results/baseline-1.txt
```

Record the numeric version. The runner starts a new session with that agent version and sends the synthetic ADR. Each run costs money. Review the idle event and the response; stop if it failed, stopped early, used unexpected tools or produced no complete review. An idle event alone does not prove completion. Inspect existing sessions before retrying.

**Stop and check:** Does the output show the intended version and input? Save the output locally. It may include IDs; never publish raw logs. Repeat twice with distinct filenames if budget permits. Record actual run count, not the suggested count.

**Reflect:** Did it challenge assumptions, consider alternatives, account for team size and operational load, request evidence, ask useful questions and introduce new perspectives? Use the common rubric in the [notebook](../experiment-notes.md). Note missing or fabricated evidence separately. Avoid reading the author's findings before rating your own results.
