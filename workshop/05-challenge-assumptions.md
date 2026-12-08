# 04 · Compare behavior

[Previous](03-change-instructions.md) · [Home](../README.md) · [Next](05-challenge-assumptions.md)

**Goal:** assess the revised instructions without confusing deployment success with behavioral improvement. Keep model, input and runner budget constant; use fresh sessions and explicit versions.

Windows:

```powershell
python review.py --version "$V2" | Tee-Object -FilePath ".\results\updated-1.txt"
$LASTEXITCODE
```

macOS:

```bash
set -o pipefail
python review.py --version "$V2" | tee results/updated-1.txt
```

Repeat with updated-2 and updated-3 filenames if budget permits and compare with the corresponding baseline runs. Inspect completion after every run. If a session stopped early, mark it incomplete rather than scoring it as a normal review.

**Stop and check:** evaluate both versions using the same rubric in the [notebook](../experiment-notes.md). Compare specific excerpts, not length alone. Look for actionable alternatives, total cost, reversibility, prioritization, objectivity and concision. Note where the updated agent interprets evidence more aggressively or introduces unsupported assumptions.

**Reflect:** Did adding instructions change the quality, or just the emphasis? What possible regression deserves a contrasting test? Do not infer a percentage improvement or general reliability from a few responses.
