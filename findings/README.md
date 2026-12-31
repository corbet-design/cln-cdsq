# Findings

Production conclusions belong at `findings/<category>/<entry path>/<date>-<name>.toml` (`cds/docs/LOOP.md`). Individual check runs, person remarks, and outlet returns stay where they arise (`cgs`, `cai`, outlets); only the traced conclusion lives here.

## Fields of a finding

```toml
contract = 1
category = "<category>"
entry = "<entry path and optional + shared>"
commit = "<40- or 64-char commit hash of the entry>"
works = ["<work id and version in generator records>"]   # references only, never copies
field = "<field id or whole>"
seen = "<what failed or drifted across those works>"
link = "<order|entry|form|check|generator|prompt|model|outlet|unknown>"
sure = "<guess|likely|shown>"
why = "<evidence from chain comparison, or single comparison needed when guess/unknown>"
leads_to = "<category/trial or change; empty while open>"
```

Follow [../tracing.md](../tracing.md) before setting `link` and `sure`. Never copy media files or review records here.
