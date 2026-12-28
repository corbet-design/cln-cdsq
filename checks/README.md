# Checks

One file per category (`<category>.toml`), matching every field of `<category>/form.toml` in order (plus `field = "whole"` checks for cross-field or output quality), and [description.toml](description.toml) for pre-review trial checks in `cdse`.

A check proposes how `code`, `model`, or `person` tells whether a work keeps a requirement. Every check ends as `passed`, `failed`, or `unproven` (`tool = ""` is `unproven`, never `passed`). Checks never hold entry values and never block a work; generators use them to adjust or retry.
