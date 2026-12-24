"""Check translation metadata, JSON, and repository boundaries."""

import json
import re
import subprocess
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL_DIRS = {"upstream", "dist", "work"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)")
WORKSHOP_ID = re.compile(r"[1-9][0-9]*")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def check_translations(root):
    errors = []
    paths = (
        path for folder in ("mods", "contributions") for path in (root / folder).rglob("*.json")
    )
    for path in sorted(paths):
        try:
            json.loads(
                path.read_text(encoding="utf-8"),
                object_pairs_hook=unique_object,
                parse_constant=reject_constant,
            )
        except (OSError, ValueError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
    return errors


def check_mods(root):
    errors = []
    mods = root / "mods"
    ids = {}
    for folder in sorted(mods.iterdir()):
        if not folder.is_dir():
            continue
        if not SLUG.fullmatch(folder.name):
            errors.append(f"{folder.name}: invalid mod slug")
        path = folder / "mod.toml"
        try:
            meta = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
            continue
        for field in ("name", "game_build", "version", "source_workshop_id"):
            value = meta.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{path.relative_to(root)}: missing or invalid {field}")
        for field, regex in (
            ("version", VERSION),
            ("source_workshop_id", WORKSHOP_ID),
            ("translation_workshop_id", WORKSHOP_ID),
        ):
            if field in meta:
                value = meta[field]
                if not isinstance(value, str) or not regex.fullmatch(value):
                    errors.append(f"{path.relative_to(root)}: invalid {field}")
        for field in ("source_workshop_id", "translation_workshop_id"):
            value = meta.get(field)
            if isinstance(value, str) and WORKSHOP_ID.fullmatch(value):
                if value in ids:
                    errors.append(
                        f"{path.relative_to(root)}: ID {value} already used by {ids[value]}"
                    )
                else:
                    ids[value] = f"{folder.name}/{field}"
        if "source_version" in meta and (
            not isinstance(meta["source_version"], str) or not meta["source_version"].strip()
        ):
            errors.append(f"{path.relative_to(root)}: invalid source_version")
        for required in ("README.md", "CHANGELOG.md"):
            if not (folder / required).is_file():
                errors.append(f"{folder.relative_to(root)}: missing {required}")
        if not (folder / "translations").is_dir():
            errors.append(f"{folder.relative_to(root)}: missing translations directory")
    return errors


def check_tracked_paths(paths):
    return [
        f"{path}: local-only directory must not be tracked"
        for path in paths
        if path.split("/", 1)[0] in LOCAL_DIRS
    ]


def main():
    tracked = (
        subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        .decode("utf-8", errors="surrogateescape")
        .split("\0")
    )
    errors = check_tracked_paths(tracked) + check_mods(ROOT) + check_translations(ROOT)
    if errors:
        print("\n".join(errors))
        return 1
    print("Repository and translation checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
