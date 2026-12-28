"""Checks findings/ layout and TOML files against cds/docs/LOOP.md."""
import datetime
import pathlib
import re
import sys
import tomllib

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
FILENAME = re.compile(r"(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.toml")
HASH = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
ALLOWED_KEYS = {
    "contract", "category", "entry", "commit", "works",
    "field", "seen", "link", "sure", "why", "leads_to",
}
LINKS = {
    "order", "entry", "form", "check", "generator",
    "prompt", "model", "outlet", "unknown",
}
SURES = {"guess", "likely", "shown"}


def non_empty_str(data, key, where, faults):
    val = data.get(key)
    if not isinstance(val, str) or not val.strip():
        faults.append(f"{where}: {key} must be a non-empty string")
        return ""
    return val


def check_entry_expr(entry, where, faults):
    parts = [p.strip() for p in entry.split("+")]
    if any(not p for p in parts):
        faults.append(f"{where}: invalid entry {entry!r}")
        return None
    for part in parts:
        segs = part.split("/")
        if not all(NAME.fullmatch(s) for s in segs):
            faults.append(f"{where}: entry segment in {part!r} is not a plain name")
            return None
    return parts[0]


def check_finding(path, findings_dir, faults):
    where = path.relative_to(findings_dir.parent)
    if path.is_symlink():
        faults.append(f"{where}: symlinks are not allowed")
        return
    if path.suffix != ".toml":
        faults.append(f"{where}: finding files must end in .toml")
        return

    rel = path.relative_to(findings_dir)
    if len(rel.parts) < 3:
        faults.append(f"{where}: path must be findings/<category>/<entry path>/<date>-<name>.toml")
        return

    m = FILENAME.fullmatch(path.name)
    if not m:
        faults.append(f"{where}: filename must be <YYYY-MM-DD>-<name>.toml")
    else:
        try:
            datetime.date.fromisoformat(m.group(1))
        except ValueError as err:
            faults.append(f"{where}: invalid date {m.group(1)!r}: {err}")

    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        faults.append(f"{where}: {err}")
        return

    if type(data.get("contract")) is not int or data.get("contract") != 1:
        faults.append(f"{where}: contract must be 1")
    faults.extend(f"{where}: unknown key {k}" for k in sorted(data.keys() - ALLOWED_KEYS))

    category = non_empty_str(data, "category", where, faults)
    if category:
        if not NAME.fullmatch(category):
            faults.append(f"{where}: category {category!r} must be a plain name")
        if rel.parts[0] != category:
            faults.append(f"{where}: path category {rel.parts[0]!r} does not match category {category!r}")

    entry = non_empty_str(data, "entry", where, faults)
    if entry:
        primary = check_entry_expr(entry, where, faults)
        path_entry = "/".join(rel.parts[1:-1])
        if primary and path_entry != primary:
            faults.append(f"{where}: path entry {path_entry!r} does not match entry {primary!r}")

    commit = non_empty_str(data, "commit", where, faults)
    if commit and not HASH.fullmatch(commit):
        faults.append(f"{where}: commit {commit!r} must be a 40- or 64-character hex hash")

    works = data.get("works")
    if not isinstance(works, list) or not works or not all(isinstance(w, str) and w.strip() for w in works):
        faults.append(f"{where}: works must be a non-empty list of non-empty reference strings")

    field = non_empty_str(data, "field", where, faults)
    if field and field != "whole" and not NAME.fullmatch(field):
        faults.append(f"{where}: field {field!r} must be 'whole' or a plain name")

    non_empty_str(data, "seen", where, faults)

    link = non_empty_str(data, "link", where, faults)
    if link and link not in LINKS:
        faults.append(f"{where}: unknown link {link!r}")

    sure = non_empty_str(data, "sure", where, faults)
    if sure and sure not in SURES:
        faults.append(f"{where}: unknown sure {sure!r}")

    non_empty_str(data, "why", where, faults)

    leads_to = data.get("leads_to")
    if not isinstance(leads_to, str):
        faults.append(f"{where}: leads_to must be a string")


def check_root(root):
    faults = []
    findings_dir = root / "findings"
    if not findings_dir.is_dir():
        faults.append("findings/ is missing")
        return faults, 0
    if not (findings_dir / "README.md").is_file():
        faults.append("findings/README.md is missing")

    count = 0
    for path in sorted(findings_dir.rglob("*")):
        if path.is_symlink():
            faults.append(f"{path.relative_to(root)}: symlinks are not allowed")
            continue
        if path.is_dir() or path == findings_dir / "README.md":
            continue
        if path.name in (".gitkeep", ".gitignore", ".gitattributes"):
            continue
        count += 1
        check_finding(path, findings_dir, faults)
    return faults, count


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_ROOT
    faults, count = check_root(target)
    print("\n".join(faults) if faults else f"findings hold: {count} findings")
    sys.exit(1 if faults else 0)
