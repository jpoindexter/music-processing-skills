"""Rebuild the public index from the primary SKILL.md records."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from run import AREAS, LABS, read_catalog

rows = read_catalog()
lines = ["# Procedure index", "",
         "Rows link to the actual instructions. PDF numbers are viewer indices in the 509-page 2015 file. "
         "Use the section number across printings. A lab is a small executable example, not a full product.", ""]
for chapter, area in enumerate(AREAS, 1):
    subset = sorted((r for r in rows.values() if r["section"].startswith(str(chapter))),
                    key=lambda r: r["pages"])
    lines += [f"## {chapter}. {area} ({len(subset)})", "", "| Procedure | Section | PDF | Lab |",
              "|---|---|---|---|"]
    for row in subset:
        sid = row["id"]
        lab = "yes" if sid in LABS else ""
        a, b = row["pages"]
        lines.append(f"| [{row['title']}](skills/{sid}/SKILL.md) | {row['section']} | {a}–{b} | {lab} |")
    lines.append("")
(ROOT/"CATALOG.md").write_text("\n".join(lines), encoding="utf-8")
