"""Checks checks/*.toml against cds/docs/LOOP.md and optionally against category form.toml files."""
import argparse
import pathlib
import re
import sys
import tomllib

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ALLOWED_TOP = {"contract", "category", "check"}
ALLOWED_CHECK = {"field", "who", "how", "measure", "tool", "ask", "kept", "reason"}
WHO_VALUES = {"code", "model", "person"}
REASON_CODES = {
    "format", "size", "off_brief", "off_style", "text_wrong", "defect",
    "likeness", "unsafe", "duplicate", "dimensions", "safe_area", "contrast",
    "palette", "type", "mark", "text_unreadable", "watermark", "alt_text",
    "duration", "loudness", "clipping", "noise", "silence", "language",
    "voice", "pronunciation", "pace", "prosody", "captions",
}


def non_empty_str(data, key, ctx, faults):
    val = data.get(key)
    if not isinstance(val, str) or not val.strip():
        faults.append(f"{ctx}: {key} must be a non-empty string")
        return ""
    return val


def opt_str(data, key, ctx, faults):
    if key not in data:
        return None
    val = data[key]
    if not isinstance(val, str):
        faults.append(f"{ctx}: {key} must be a string")
        return None
    return val


def check_file(path, root, faults):
    where = path.relative_to(root)
    if path.is_symlink():
        faults.append(f"{where}: symlinks are not allowed")
        return None, []
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        faults.append(f"{where}: {err}")
        return None, []

    if type(data.get("contract")) is not int or data.get("contract") != 1:
        faults.append(f"{where}: contract must be 1")
    faults.extend(f"{where}: unknown key {k}" for k in sorted(data.keys() - ALLOWED_TOP))

    category = non_empty_str(data, "category", where, faults)
    if category and not NAME.fullmatch(category):
        faults.append(f"{where}: category {category!r} must be a plain name")
    if category and category != path.stem:
        faults.append(f"{where}: category {category!r} does not match file name {path.stem!r}")

    checks = data.get("check")
    if not isinstance(checks, list) or not checks:
        faults.append(f"{where}: must define at least one [[check]]")
        return category, []

    seen = set()
    parsed = []
    for idx, item in enumerate(checks):
        label = item.get("field") if isinstance(item, dict) and isinstance(item.get("field"), str) else f"check[{idx}]"
        ctx = f"{where}: check {label}"
        if not isinstance(item, dict):
            faults.append(f"{ctx}: must be a table")
            continue
        faults.extend(f"{ctx}: unknown key {k}" for k in sorted(item.keys() - ALLOWED_CHECK))

        field = non_empty_str(item, "field", ctx, faults)
        if field:
            if field != "whole" and not NAME.fullmatch(field):
                faults.append(f"{ctx}: field {field!r} must be 'whole' or a plain name")
            if field != "whole":
                if field in seen:
                    faults.append(f"{ctx}: duplicate check for field {field!r}")
                seen.add(field)

        who = non_empty_str(item, "who", ctx, faults)
        if who and who not in WHO_VALUES:
            faults.append(f"{ctx}: who {who!r} must be code, model, or person")

        non_empty_str(item, "how", ctx, faults)
        non_empty_str(item, "kept", ctx, faults)

        measure = opt_str(item, "measure", ctx, faults)
        ask = opt_str(item, "ask", ctx, faults)
        opt_str(item, "tool", ctx, faults)
        reason = opt_str(item, "reason", ctx, faults)

        if who == "code":
            if measure is None or not measure.strip():
                faults.append(f"{ctx}: code check requires a non-empty measure")
            if ask is not None:
                faults.append(f"{ctx}: ask is only for person or model checks")
        elif who in ("person", "model"):
            if ask is None or not ask.strip():
                faults.append(f"{ctx}: {who} check requires a non-empty ask")
            if measure is not None:
                faults.append(f"{ctx}: measure is only for code checks")

        if reason and reason not in REASON_CODES:
            faults.append(f"{ctx}: unknown reason {reason!r}")

        parsed.append({"field": field, "who": who, "measure": measure or ""})
    return category, parsed


def check_against_pieces(by_category, pieces_dir, faults):
    forms = {}
    for form_path in sorted(pieces_dir.glob("*/form.toml")):
        try:
            form = tomllib.loads(form_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as err:
            faults.append(f"{form_path}: {err}")
            continue
        cat = form.get("category", "")
        fields = [(f["id"], f["check"]) for f in form.get("field", []) + form.get("part_field", [])]
        if fields:
            forms[cat] = fields

    for cat, expected_fields in sorted(forms.items()):
        if cat not in by_category:
            faults.append(f"checks/{cat}.toml is missing for {cat}/form.toml")
            continue
        got = [(c["field"], c["who"]) for c in by_category[cat] if c["field"] != "whole"]
        exp_names = [f for f, _ in expected_fields]
        got_names = [f for f, _ in got]
        if got_names != exp_names:
            missing = [f for f in exp_names if f not in got_names]
            extra = [f for f in got_names if f not in exp_names]
            faults.append(f"checks/{cat}.toml: field list or order differs from form.toml (missing={missing}, extra={extra})")
        for (gf, gw), (ef, ew) in zip(got, expected_fields):
            if gf == ef and gw != ew:
                faults.append(f"checks/{cat}.toml: {gf}: who is {gw!r}, form.toml says {ew!r}")

    for cat in sorted(by_category):
        if cat != "description" and cat not in forms:
            faults.append(f"checks/{cat}.toml: no matching form.toml under {pieces_dir}")


def check_root(root, pieces_dir=None):
    faults = []
    for name in ("README.md", "guide.md", "tracing.md"):
        if not (root / name).is_file():
            faults.append(f"{name} is missing")

    checks_dir = root / "checks"
    if not checks_dir.is_dir():
        faults.append("checks/ is missing")
        return faults, 0, 0
    if not (checks_dir / "README.md").is_file():
        faults.append("checks/README.md is missing")

    by_category = {}
    total_checks = 0
    for path in sorted(checks_dir.iterdir()):
        if path.name in (".gitkeep", ".gitignore", ".gitattributes", "README.md"):
            continue
        if path.is_symlink():
            faults.append(f"{path.relative_to(root)}: symlinks are not allowed")
            continue
        if path.is_dir():
            faults.append(f"{path.relative_to(root)}: subdirectories are not allowed in checks/")
            continue
        if path.suffix != ".toml":
            faults.append(f"{path.relative_to(root)}: check files must end in .toml")
            continue
        if not NAME.fullmatch(path.stem):
            faults.append(f"{path.relative_to(root)}: filename stem must be a plain name")
            continue
        category, parsed = check_file(path, root, faults)
        total_checks += len(parsed)
        if category:
            by_category[category] = parsed

    if pieces_dir is not None:
        check_against_pieces(by_category, pieces_dir, faults)

    return faults, len(by_category), total_checks


def main():
    parser = argparse.ArgumentParser(description="Validate cdsq checks.")
    parser.add_argument("target", nargs="?", default=str(DEFAULT_ROOT))
    parser.add_argument("--pieces", default=None, help="Directory holding sibling category repos")
    args = parser.parse_args()
    target = pathlib.Path(args.target).resolve()
    pieces = pathlib.Path(args.pieces).resolve() if args.pieces else None
    faults, cats, total = check_root(target, pieces)
    print("\n".join(faults) if faults else f"checks hold: {cats} files, {total} checks")
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()
