# cdsq: design, quality

**How production works are measured against design, and how failures are traced back to their link.**

| | |
|---|---|
| Family | design (`cds`, content design system) |
| Letter | `q`, quality |
| Belongs here | field checks (`checks/<category>.toml`), pre-review description checks (`checks/description.toml`), error-chain tracing (`tracing.md`), and production conclusions (`findings/`) |
| Border | checks propose how to tell whether a field held; they never block a work. Technical soundness stays in technical quality tooling outside `cds`; gate decisions stay in `cdsr`; trials stay in `cdse`; model scores and statistical math stay in model evaluation and statistical tooling |

## Layout

| Path | Holds |
|---|---|
| [checks/](checks/README.md) | `checks/<category>.toml` (one check per field of each form) and `checks/description.toml` |
| [findings/](findings/README.md) | `findings/<category>/<entry path>/<date>-<name>.toml`: conclusions traced from production signals |
| [guide.md](guide.md) | how to write a check, allowed reason codes, and canonical measures |
| [tracing.md](tracing.md) | how to walk back the production chain to find where a failure came from |
| `.ci/` | `checks_check.py`, `findings_check.py`, and `runner-suite.json` |

The family idea, fixed layout, and loop live in `cds/docs/CONCEPT.md`, `cds/docs/LAYOUT.md`, and `cds/docs/LOOP.md`.
