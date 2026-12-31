# How to write a check

Checks live in `checks/<category>.toml` (`cds/docs/LOOP.md`) and tell `code`, `model`, or `person` whether a work keeps a field of `<category>/form.toml` or a whole-work requirement (`field = "whole"`).

The person is the editor (`cds/docs/LOOP.md`): their qualitative word and quantitative outside success are never merged into one number. Checks say only whether a requirement was kept, never whether a work is good, and never stop a generator; what may go online is decided by the gate of the place it goes to (`cwbq` for web pages).

## Rules for `checks/<category>.toml`

1. **Match the form in order**: write one `[[check]]` per `[[field]]` and `[[part_field]]` in `<category>/form.toml`, in the same order, never naming a field twice. Append cross-field or whole-output checks at the end with `field = "whole"`.
2. **Keep `who` from the form**: copy `check` (`code`, `model`, or `person`) verbatim into `who`.
3. **Write a reproducible `how`**: state exact steps, metrics, and starting values with sources (`# Source: ...` above `[[check]]`). Use blind playback, matched loudness (ITU-R BS.1770), neutral displays, and swapped `A,B`/`B,A` order for `model` comparisons. Never approve motion from sparse contact sheets; step consecutive frames around flagged events at 100% and watch at speed (`one-shot` by Imaginative Prompting, MIT, `tools/frames.py`, https://github.com/Imaginative-Prompting/one-shot).
4. **Canonical `measure` names (`who = "code"` only)**: reuse the same dotted name across categories (e.g. `colour.srgb`, `layout.margin`); omit `measure` on `model` and `person` checks.
5. **Honest `tool` state**: put `"cgsq measure"` only where `cgsq` computes that check today (`audio.duration`, `audio.loudness`, raster `image.aspect`); otherwise leave `tool = ""` ("no tool yet"). Never enter a web page's gate or a generator's own check here: a generator that measures a field itself refuses the order when the check already names a tool (`cgs`, `crates/cgs/src/kit.rs`: "which already names a tool"), so a name in `look` would stop decks, graphics and papers.
6. **One yes/no `ask` (`person` or `model` only)**: phrase `ask` as a single yes/no question; omit on `code` checks.
7. **Plain `kept` and `reason`**: state when the check holds, and map `reason` to `crates/cgs/src/reason.rs` of `cgs` (or `""`).

## Sources

`one-shot`, `claude-video-skills`, `most-satisfying-animation`, `de-kat-windmill`, `video-to-scene` (Imaginative Prompting) and `wegoplace` (NeedWright LLC), named by file in `# Source:` comments, are public repositories under https://github.com/Imaginative-Prompting; code is MIT, writing CC BY 4.0 where a repository says so.

## Who measures what

| Who | For | Finds its checks by |
|---|---|---|
| the generator | what it makes, while it makes it | the fields it declares in `answers` |
| `cgsq measure` | sound and picture files | `tool = "cgsq measure"` |
| `cwbq check` | a finished web page before it goes online, whoever made it | the name in `measure`; `tool` does not matter to it |

`cwbq` reads what `cds checks --kind <kind> --json` writes. It takes these measures: `layout.content_width`, `layout.target_size`, `type.line_measure`, `type.font_family`, `type.font_size`, `colour.srgb` (ground, ink, accent), `colour.polarity`, `colour.contrast`, `colour.contrast_composited`, `web.section_count`, `web.transfer_kb`, `web.font_loading`, `web.share_card`, `web.machine_views`, `web.landmarks`, `web.alt_text`, `web.reflow`. A new web check that uses one of these names is measured at once; a new name has to be built there first.

A page goes online only with a `cwbq` pass, so for web pages these checks do decide. The questions for a model must be answered by one that did not build the page. A question for a person never holds a page up; a person's "no" fails it.

## Passed, failed, or unproven — and self-tests

- **Three states only**: every check ends as `passed`, `failed`, or `unproven`. (`cwbq` splits the last: `unproven` = somebody could have looked and did not, which holds the page back; `unmeasured` = nobody can look yet, which does not and is always named.) Any check with `tool = ""` or not run stays `unproven` (matching `cgs` root `OpenCheck` and `video-to-scene` by Imaginative Prompting, MIT, `v2s/gate.py`, https://github.com/Imaginative-Prompting/video-to-scene) and is never marked `passed`; an empty check set fails.
- **Checks must be able to fail**: every automated check ships with a planted-fault test (printing what was planted; "nothing to plant on" fails), verifies `compared == expected` frames/items, and refuses unknown IDs (`claude-video-skills` `skills/render-checks/SKILL.md:128-138`, https://github.com/Imaginative-Prompting/claude-video-skills, by Imaginative Prompting, and `wegoplace` `scripts/ds_theme_check.mjs:19-30`, https://github.com/Imaginative-Prompting/wegoplace, by NeedWright LLC, both MIT).

## Model calibration (what a model may judge)

Evidence from `most-satisfying-animation/grades/README.md` and `grades/2-channel-owner/grades.json` (CC BY 4.0, Imaginative Prompting, https://github.com/Imaginative-Prompting/most-satisfying-animation): across three animated loops graded out of 50 (`[satisfying, picture, sound, loop, finish]`), the channel's owner gave `21.75` (midpoint of `21.5–22`, Sōzu), `21.0` (midpoint of `20.5–21.5`, Drawn to Scale), and `17.0` (First Impression). Nine blind model runs (Fable 5.2, GPT-6.2 Astra, Gemini 4 Neon) scored `10.25` to `27.00` higher (MAE `18.31/50`; `20.25/50` on others' work) and inverted the owner's ranking (`Drawn to Scale` 42.67, `First Impression` 36.33, `Sōzu` 35.67).

Per-criterion blind MAE: `loop` MAE `5.67` (models scored 9–10/10 on pixel-matched joins regardless of cleverness), `satisfying` MAE `4.44`, `picture` MAE `4.11`, `finish` MAE `2.94`, `sound` MAE `1.81` (signed ME `+1.14`; models could not hear, yet waveform/spectral checks caught cutoffs, ducking, and early hits). Models missed absurd premises, dead stillness, and nauseating camera motion. Therefore use `model` only for narrow yes/no defect and trait checks (`never`, missing items, concrete visual/spectral slips); never use model `/10` totals or taste judgments in place of `person` or `code`.

## What `cgsq` still has to build

Three checks run via `cgsq measure` today (`audio.duration`, `audio.loudness`, raster `image.aspect`). On web pages `cwbq` takes the measures listed under "Who measures what"; they stay in the table because no program measures them in the other kinds of work. The remaining **175 waiting checks** across **132 measures** (`tool = ""`) are:

| Category | Waiting | Measures (`tool = ""`) |
|---|---|---|
| `brand` | 13 | `colour.palette`, `colour.polarity`, `colour.srgb` (3), `mark.min_size_mm`, `mark.min_size_px`, `text.exact_match` (3), `type.font_family` (3) |
| `cad` | 11 | `colour.srgb`, `geometry.clearance`, `geometry.edge_size`, `geometry.grounding`, `geometry.interpenetration`, `geometry.marking_depth`, `geometry.moving_clearance`, `geometry.overhang_angle`, `geometry.wall_thickness`, `material.roughness`, `mesh.uv_density` |
| `deck` | 11 | `colour.polarity`, `deck.max_text_run`, `image.aspect`, `layout.margin` (2), `layout.whitespace_ratio`, `text.max_lines`, `text.overflow`, `text.words_per_line`, `type.min_size_ratio`, `type.scale_ratio` |
| `description` | 2 | `description.blinding`, `description.form` |
| `face` | 4 | `face.eyelid_blendshapes`, `face.gaze_direction`, `face.head_yaw`, `face.mouth_blendshapes` |
| `graphic` | 11 | `colour.contrast`, `colour.fill_opacity`, `colour.ground_mode`, `colour.polarity`, `image.aspect`, `layout.canvas_width`, `layout.margin`, `shape.corner_radius`, `stroke.line_cap`, `stroke.line_join`, `stroke.width` |
| `image` | 6 | `colour.lit_albedo`, `image.clipping`, `image.light_key`, `image.saturation`, `image.texture_scale`, `image.tonal_contrast` |
| `keynote` | 4 | `timeline.duration` (2), `timeline.post_wait`, `timeline.pre_wait` |
| `look` | 34 | `colour.colourblind`, `colour.contrast`, `colour.contrast_composited`, `colour.palette`, `colour.polarity`, `colour.srgb` (12), `layout.space_base`, `layout.space_steps`, `shape.corner_radius`, `stroke.dash_style`, `stroke.width`, `surface.box_shadow`, `type.font_family` (3), `type.font_size`, `type.font_steps`, `type.font_weight` (2), `type.letter_spacing`, `type.line_height` (2), `type.scale_ratio` |
| `motion` | 14 | `camera.reversal`, `camera.speed`, `geometry.interpenetration`, `motion.grounding`, `motion.loop`, `motion.move_duration`, `motion.stagger`, `video.audio_sync`, `video.cadence`, `video.cut_rhythm`, `video.encoded_stream`, `video.flicker`, `video.frame_jump`, `video.shot_duration` |
| `outline` | 5 | `structure.part_level`, `structure.part_share`, `structure.part_size`, `structure.total_size`, `structure.unit` |
| `page` | 32 | `layout.baseline_grid`, `layout.column_gap`, `layout.column_rule`, `layout.columns`, `layout.margin` (4), `layout.margin_column_gap`, `layout.margin_column_width`, `page.binding_offset`, `page.bleed`, `page.bottom_edge`, `page.fold_marks`, `page.format`, `page.height`, `page.margin_place` (2), `page.margin_rule` (2), `page.numbering`, `page.opener_sinkage`, `page.orientation`, `page.section_start`, `page.sides`, `page.width`, `text.alignment`, `text.hyphenation`, `text.indent_size`, `text.paragraph_gap`, `text.paragraph_signal`, `type.line_measure` |
| `sound` | 6 | `audio.key`, `audio.level_safety`, `audio.register`, `audio.seam`, `audio.stereo_width`, `audio.tempo_bpm` |
| `tone` | 13 | `text.aside_marks`, `text.contractions`, `text.emoji`, `text.emphasis`, `text.exclamation_marks`, `text.heading_case`, `text.language_tag`, `text.line_syllables`, `text.paragraph_length`, `text.prefer_words`, `text.rhyme`, `text.sentence_length`, `text.sentence_length_sd` |
| `ui` | 5 | `layout.target_size`, `ui.a11y`, `ui.phone_budget`, `ui.phone_layout`, `ui.state_pair` |
| `voice` | 4 | `speech.intelligibility`, `speech.pace`, `speech.pitch_hz`, `speech.pitch_range_st` |

Run `cds check . --pieces ..` and `python3 -I tools/checks_check.py --pieces ..` to verify all check files against every category `form.toml`; `cds` comes from <https://git.corbet.ch/corbet-design/cln-cds>.
