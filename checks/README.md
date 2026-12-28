# Checks

One file per category (`<category>.toml`), matching every field of `<category>/form.toml` in order, plus [description.toml](description.toml) for checking trial candidates in `cdse` before a person reviews them.

A check is a proposal for how `code`, `model`, or `person` tells whether a work keeps a field. It never holds entry values and never blocks a work; generators use check results to adjust or retry.
