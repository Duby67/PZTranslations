"""Build local B42 overrides from the user's installed Workshop files."""

import argparse
import hashlib
import json
import re
import shutil
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSHOP = Path("C:/Program Files (x86)/Steam/steamapps/workshop/content/108600")


def patch(source, spec, keys):
    if hashlib.sha256(source.encode()).hexdigest() != spec["sha256"]:
        raise ValueError(f"Original changed: {spec['source']}")
    lines = source.splitlines(keepends=True)
    for edit in spec["changes"]:
        i = edit["line"] - 1
        key, text = edit["key"], edit["text"]
        if key not in keys or not keys[key] or not re.fullmatch(r"[\w]+", key):
            raise ValueError(f"Invalid translation: {key}")
        matches = [s for s in re.findall(r'"([^"]*)"', lines[i]) if text in s]
        if len(matches) != 1 or matches[0].strip() != text:
            raise ValueError(f"Unexpected literal at {spec['source']}:{i + 1}")
        literal = matches[0]
        left, _, right = literal.partition(text)
        # SWMG's DisplayMessage translates its argument internally.
        lookup = f'getTextOrNull("{key}")'
        if edit.get("pass_key"):
            lookup += f' and "{key}"'
        expr = f'({lookup} or "{text}")'
        if left:
            expr = f'"{left}" .. ' + expr
        if right:
            expr += f' .. "{right}"'
        lines[i] = lines[i].replace(f'"{literal}"', expr)
    return "".join(lines)


def build(mod, workshop, output):
    meta = tomllib.loads((mod / "mod.toml").read_text(encoding="utf8"))
    plan = json.loads((mod / "runtime/patches.json").read_text(encoding="utf8"))
    mid = plan["id"]
    translations = mod / "translations" / mid
    keys = {}
    for path in translations.rglob("*.json"):
        keys.update(json.loads(path.read_text(encoding="utf8")))
    original = workshop / meta["source_workshop_id"]
    if not re.fullmatch(r"[\w-]+", mid):
        raise ValueError(mid)
    dest = output / mod.name
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temp:
        contents = Path(temp) / "Contents"
        base = contents / "mods" / mid
        target = base / "42"
        shutil.copytree(translations, target)
        (base / "common").mkdir()
        hooks = mod / "runtime" / mid
        if hooks.is_dir():
            shutil.copytree(hooks, target, dirs_exist_ok=True)
        for spec in plan["files"]:
            path = Path(spec["source"])
            if path.anchor or ".." in path.parts or path.suffix != ".lua":
                raise ValueError(path)
            rel = Path(*path.parts[path.parts.index("media") :])
            source = (original / path).read_text(encoding="utf-8-sig")
            result = patch(source, spec, keys)
            (target / rel).parent.mkdir(parents=True, exist_ok=True)
            with (target / rel).open("x", encoding="utf8", newline="\n") as file:
                file.write(result)
        (target / "mod.info").write_text(
            f"name={meta['name']}\nid={mid}\nmodversion={meta['version']}\n"
            f"versionMin={meta['game_build']}\nrequire={plan['require']}\n",
            encoding="utf8",
        )
        dest.mkdir(exist_ok=True)
        previous = dest / "Contents"
        if previous.exists():
            if not (previous / "mods" / mid / "42/mod.info").is_file():
                raise ValueError(f"Unexpected output: {previous}")
            previous.rename(Path(temp) / "previous")
        try:
            contents.rename(previous)
        except OSError:
            if (Path(temp) / "previous").exists():
                (Path(temp) / "previous").rename(previous)
            raise


def main():
    mods = {p.parents[1].name: p.parents[1] for p in (ROOT / "mods").glob("*/runtime/patches.json")}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", choices=["all", *sorted(mods)])
    parser.add_argument("--workshop", type=Path, default=WORKSHOP)
    args = parser.parse_args()
    failed = []
    for slug in sorted(mods) if args.slug == "all" else [args.slug]:
        try:
            build(mods[slug], args.workshop, ROOT / "dist/lua")
        except (OSError, ValueError) as error:
            failed.append(f"{slug}: {error}")
        else:
            print(f"Built {slug}")
    if failed:
        raise SystemExit("\n".join(failed))


if __name__ == "__main__":
    main()
