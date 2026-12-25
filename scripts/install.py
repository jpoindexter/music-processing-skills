#!/usr/bin/env python3
"""Link skills without replacing other installations. Works from any directory."""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", type=Path, default=Path(os.environ.get("CODEX_HOME", "~/.codex"))/"skills")
parser.add_argument("--router-only", action="store_true", help="keep leaf procedures available through the runner")
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--check", action="store_true")
mode.add_argument("--remove", action="store_true", help="remove only matching links to this checkout")
args = parser.parse_args()
dest = args.root.expanduser().resolve()
sources = [p.parent for p in sorted((ROOT/"skills").glob("*/SKILL.md"))
           if not args.router_only or p.parent.name == "music-processing"]
if not sources or dest == ROOT/"skills":
    parser.error("Choose a separate skill directory and a full checkout")
own, missing, conflicts = [], [], []
for source in sources:
    target = dest/source.name
    if target.is_symlink() and target.resolve() == source:
        own.append(target)
    elif target.is_symlink() or target.exists():
        conflicts.append(target)
    else:
        missing.append((source, target))
if args.remove:
    for link in own:
        if link.is_symlink() and link.resolve() == ROOT/"skills"/link.name:
            link.unlink()
    print(f"Removed {len(own)} matching links")
elif conflicts:
    parser.error("No changes. Occupied names: " + ", ".join(map(str, conflicts)))
elif args.check and missing:
    parser.error(f"{len(missing)} missing links, starting with {missing[0][1]}")
else:
    if missing:
        dest.mkdir(parents=True, exist_ok=True)
        for source, target in missing:
            target.symlink_to(source, target_is_directory=True)
    print(f"{len(sources)} linked skills at {dest}")
