"""What `cds check .` does not yet refuse here. Each rule goes into cds, then out of here.

With `--pieces <dir>` (the folder that holds the category repositories) every check file is also held
against its form.
"""
import argparse
import pathlib
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REASON_CODES = {
    "format", "size", "off_brief", "off_style", "text_wrong", "defect",
    "likeness", "unsafe", "duplicate", "dimensions", "safe_area", "contrast",
    "palette", "type", "mark", "text_unreadable", "watermark", "alt_text",
    "duration", "loudness", "clipping", "noise", "silence", "language",
    "voice", "pronunciation", "pace", "prosody", "captions",
}


def table(path):
    """The file as TOML; an empty table if it cannot be read, which `cds check` reports itself."""
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def check_file(path, faults):
    """Returns the fields the file has a check for, in their order."""
    where = path.relative_to(ROOT)
    checks = table(path).get("check")
    if not isinstance(checks, list) or not checks:
        faults.append(f"{where}: must define at least one [[check]]")
        return []
    fields = []
    for check in checks:
        if not isinstance(check, dict):
            continue
        field, who = check.get("field"), check.get("who")
        fields.append(field)
        if who == "code" and "ask" in check:
            faults.append(f"{where}: check {field}: ask is only for person or model checks")
        if who in ("person", "model") and not str(check.get("ask", "")).strip():
            faults.append(f"{where}: check {field}: {who} check requires a non-empty ask")
        if check.get("reason") and check["reason"] not in REASON_CODES:
            faults.append(f"{where}: check {field}: unknown reason {check['reason']!r}")
    return [field for field in fields if field != "whole"]


def check_against_pieces(fields_by_category, pieces, faults):
    """Every form has a check file, with its fields in the form's order."""
    for path in sorted(pieces.glob("*/form.toml")):
        form = table(path)
        category = form.get("category", "")
        expected = [f["id"] for f in form.get("field", []) + form.get("part_field", [])]
        if not expected:
            continue
        got = fields_by_category.get(category)
        if got is None:
            faults.append(f"checks/{category}.toml is missing for its form.toml")
        elif got != expected:
            missing = [f for f in expected if f not in got]
            faults.append(f"checks/{category}.toml: field list or order differs from form.toml (missing={missing})")


def check_findings(faults):
    for path in sorted((ROOT / "findings").rglob("*.toml")):
        if "leads_to" not in table(path):
            faults.append(f"{path.relative_to(ROOT)}: leads_to must be a string")


def main():
    parser = argparse.ArgumentParser(description="The checks of cdsq that cds does not yet do.")
    parser.add_argument("--pieces", type=pathlib.Path, help="folder with the category repositories")
    args = parser.parse_args()
    required = ("guide.md", "tracing.md", "checks/README.md", "findings/README.md")
    faults = [f"{name} is missing" for name in required if not (ROOT / name).is_file()]
    fields = {path.stem: check_file(path, faults) for path in sorted((ROOT / "checks").glob("*.toml"))}
    if args.pieces:
        check_against_pieces(fields, args.pieces, faults)
    check_findings(faults)
    print("\n".join(faults) if faults else f"the rest holds: {len(fields)} check files")
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()
