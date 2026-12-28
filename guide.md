# How to write a check

Checks live in `checks/<category>.toml` (`cds/docs/LOOP.md`). A check tells `code`, `model`, or `person` how to tell whether a work keeps one field of `<category>/form.toml`.

The person is the editor (`cds/docs/LOOP.md`): their word is qualitative and scarce (never turned into a mark, never guessed by a model), while outside success is quantitative and plentiful; the two are never added up into one number. Checks are neither: they say whether a description was kept, not whether it is good, and never act as a gate that blocks output.

## Rules for `checks/<category>.toml`

1. **Match the form in order**: write one `[[check]]` for every `[[field]]` and `[[part_field]]` in `<category>/form.toml`, in the same order. Never name a field twice.
2. **Keep `who` from the form**: copy `check` (`code`, `model`, or `person`) verbatim into `who`.
3. **Write a reproducible `how`**: state exact steps so two people or two programs reach the same result. For listening or viewing, use blind checks, matched loudness (ITU-R BS.1770), and neutral displays. For `model` comparisons, swap presentation order (`A,B` and `B,A`). Cite the standard or craft source in a `# Source: ...` comment line above `[[check]]` when the method has one.
4. **Use canonical `measure` names (`who = "code"` only)**: name the quantity to compute with the same dotted name across all categories (for example `colour.srgb`, `layout.margin`, `type.font_family`). Omit `measure` on `model` and `person` checks.
5. **Name `tool` when a measurement tool is wired**: set `tool` to the command or library that computes that check; otherwise leave `tool = ""`.
6. **Write one yes/no `ask` (`who = "person"` or `"model"` only)**: phrase `ask` as a single question answered yes or no. Omit `ask` on `code` checks.
7. **Propose `kept` in plain words**: state when the field counts as kept so a generator can adjust or retry.
8. **Map `reason`**: use one of the 29 allowed snake-case failure codes enforced by `.ci/checks_check.py` (`format`, `size`, `off_brief`, `off_style`, `text_wrong`, `defect`, `likeness`, `unsafe`, `duplicate`, `dimensions`, `safe_area`, `contrast`, `palette`, `type`, `mark`, `text_unreadable`, `watermark`, `alt_text`, `duration`, `loudness`, `clipping`, `noise`, `silence`, `language`, `voice`, `pronunciation`, `pace`, `prosody`, `captions`), or `""` when no code fits.

## Canonical `measure` names

Run `python3 -I .ci/checks_check.py --pieces ..` to verify all check files against every category `form.toml`. All **151** `code` checks across **108** dotted `measure` names wait for automated measurement tools (`tool = ""` today):

| Measure | Fields | Categories |
|---|---|---|
| `colour.srgb` | 16 | brand, cad, look |
| `layout.margin` | 7 | deck, graphic, page |
| `type.font_family` | 6 | brand, look |
| `colour.polarity` | 4 | brand, deck, graphic, look |
| `image.aspect` | 3 | deck, graphic, image |
| `text.exact_match` | 3 | brand |
| `colour.contrast` | 2 | graphic, look |
| `colour.palette` | 2 | brand, look |
| `page.margin_place` | 2 | page |
| `page.margin_rule` | 2 | page |
| `shape.corner_radius` | 2 | graphic, look |
| `stroke.width` | 2 | graphic, look |
| `timeline.duration` | 2 | keynote |
| `type.font_weight` | 2 | look |
| `type.line_height` | 2 | look |
| `type.scale_ratio` | 2 | deck, look |
| `audio.duration` | 1 | sound |
| `audio.key` | 1 | sound |
| `audio.loudness` | 1 | sound |
| `audio.register` | 1 | sound |
| `audio.stereo_width` | 1 | sound |
| `audio.tempo_bpm` | 1 | sound |
| `colour.fill_opacity` | 1 | graphic |
| `colour.ground_mode` | 1 | graphic |
| `deck.max_text_run` | 1 | deck |
| `description.blinding` | 1 | description |
| `description.form` | 1 | description |
| `face.eyelid_blendshapes` | 1 | face |
| `face.gaze_direction` | 1 | face |
| `face.head_yaw` | 1 | face |
| `face.mouth_blendshapes` | 1 | face |
| `geometry.clearance` | 1 | cad |
| `geometry.edge_size` | 1 | cad |
| `geometry.overhang_angle` | 1 | cad |
| `geometry.wall_thickness` | 1 | cad |
| `image.light_key` | 1 | image |
| `image.saturation` | 1 | image |
| `image.tonal_contrast` | 1 | image |
| `layout.baseline_grid` | 1 | page |
| `layout.canvas_width` | 1 | graphic |
| `layout.column_gap` | 1 | page |
| `layout.column_rule` | 1 | page |
| `layout.columns` | 1 | page |
| `layout.margin_column_gap` | 1 | page |
| `layout.margin_column_width` | 1 | page |
| `layout.space_base` | 1 | look |
| `layout.space_steps` | 1 | look |
| `layout.target_size` | 1 | ui |
| `layout.whitespace_ratio` | 1 | deck |
| `mark.min_size_mm` | 1 | brand |
| `mark.min_size_px` | 1 | brand |
| `material.roughness` | 1 | cad |
| `motion.loop` | 1 | motion |
| `motion.move_duration` | 1 | motion |
| `motion.stagger` | 1 | motion |
| `page.binding_offset` | 1 | page |
| `page.bleed` | 1 | page |
| `page.bottom_edge` | 1 | page |
| `page.fold_marks` | 1 | page |
| `page.format` | 1 | page |
| `page.height` | 1 | page |
| `page.numbering` | 1 | page |
| `page.opener_sinkage` | 1 | page |
| `page.orientation` | 1 | page |
| `page.section_start` | 1 | page |
| `page.sides` | 1 | page |
| `page.width` | 1 | page |
| `speech.pace` | 1 | voice |
| `speech.pitch_hz` | 1 | voice |
| `speech.pitch_range_st` | 1 | voice |
| `stroke.dash_style` | 1 | look |
| `stroke.line_cap` | 1 | graphic |
| `stroke.line_join` | 1 | graphic |
| `structure.part_level` | 1 | outline |
| `structure.part_share` | 1 | outline |
| `structure.part_size` | 1 | outline |
| `structure.total_size` | 1 | outline |
| `structure.unit` | 1 | outline |
| `surface.box_shadow` | 1 | look |
| `text.alignment` | 1 | page |
| `text.aside_marks` | 1 | tone |
| `text.contractions` | 1 | tone |
| `text.emoji` | 1 | tone |
| `text.emphasis` | 1 | tone |
| `text.exclamation_marks` | 1 | tone |
| `text.heading_case` | 1 | tone |
| `text.hyphenation` | 1 | page |
| `text.indent_size` | 1 | page |
| `text.language_tag` | 1 | tone |
| `text.max_lines` | 1 | deck |
| `text.overflow` | 1 | deck |
| `text.paragraph_gap` | 1 | page |
| `text.paragraph_length` | 1 | tone |
| `text.paragraph_signal` | 1 | page |
| `text.prefer_words` | 1 | tone |
| `text.sentence_length` | 1 | tone |
| `text.sentence_length_sd` | 1 | tone |
| `text.words_per_line` | 1 | deck |
| `timeline.post_wait` | 1 | keynote |
| `timeline.pre_wait` | 1 | keynote |
| `type.font_size` | 1 | look |
| `type.letter_spacing` | 1 | look |
| `type.line_measure` | 1 | page |
| `type.min_size_ratio` | 1 | deck |
| `video.audio_sync` | 1 | motion |
| `video.cadence` | 1 | motion |
| `video.cut_rhythm` | 1 | motion |
| `video.shot_duration` | 1 | motion |
