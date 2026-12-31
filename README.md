# cdsq: design, quality

**Two questions about a work: was the description kept, and does it work with people?** The checks answer the first. The second is what is used, liked and bought, and what is concluded from it stands in `findings/`. A person's word on a description, before it goes into use, belongs to `cdsr`. Here the one person counts for less, and success counts for more the more usage numbers there are; none arrive yet. Success and a person's word are kept side by side and never added up. A failure is traced back to its link.

| | |
|---|---|
| Family | design (`cds`, content design system) |
| Letter | `q`, quality |
| Belongs here | whether a description was kept: field checks (`checks/<category>.toml`) and pre-review description checks (`checks/description.toml`). Whether it works with people: conclusions from use (`findings/`). And the way back from a failure to its link (`tracing.md`) |
| Border | checks propose how to tell whether a field held; they never block a work. Whether a web page may go online is decided by the web gate `cwbq`, with these checks. Technical soundness (`cgsq`) stays in `cgs`; gate decisions stay in `cdsr`; trials stay in `cdse`; model scores stay in `cai`, the statistics in statistical tooling |

## Layout

| Path | Holds |
|---|---|
| [checks/](checks/README.md) | `checks/<category>.toml` (one check per field of each form) and `checks/description.toml` |
| [findings/](findings/README.md) | `findings/<category>/<entry path>/<date>-<name>.toml`: conclusions traced from production signals |
| [guide.md](guide.md) | how to write a check, plus the `cgsq` building list of unimplemented `measure`s |
| [tracing.md](tracing.md) | how to walk back the production chain to find where a failure came from |
| `tools/` | `checks_check.py`: what `cds check` does not yet refuse here |

`cds check .` checks this repository; `cds` comes from <https://git.corbet.ch/corbet-design/cln-cds>.

The family idea, fixed layout, and improvement loop live in `cds/docs/CONCEPT.md`, `cds/docs/LAYOUT.md`, and `cds/docs/LOOP.md`.
