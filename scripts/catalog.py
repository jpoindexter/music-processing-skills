"""Rebuild the public index from the primary SKILL.md records."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from run import AREAS, LABS, read_catalog
from section_map import section_map

rows = read_catalog()
lines = ["# Procedure index", "",
         "[Find a procedure by section](SECTIONS.md). Rows link to the actual instructions. PDF numbers are viewer indices in the 509-page 2015 file. "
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

sections = section_map(rows)
lines = ["# Find a procedure by section", "",
         "Numbers follow the 2015 edition. Page numbers refer to the supplied PDF viewer. "
         "A cited procedure names this section as its basis. A related procedure applies nearby ideas "
         "and cites a different section. A group leads to more specific entries below it.", "",
         "Try `python3 run.py section 2.1.1` for a branch or `python3 run.py section 2.1.1.1` "
         "for a single entry. [Browse by task](CATALOG.md) · [Audit notes](COVERAGE.md)", ""]
for chapter, area in enumerate(AREAS, 1):
    lines += [f"## {chapter}. {area}", "", "| Section | Starts on PDF page | Route | Procedure |",
              "|---|---:|---|---|"]
    for key, entry in sections.items():
        if key.split(".")[0] != str(chapter):
            continue
        kind = "Cited" if entry["direct"] else "Related" if entry["related"] else "Group"
        ids = entry["direct"] or ([entry["related"]] if entry["related"] else [])
        links = [f"[{rows[s]['title']}](skills/{s}/SKILL.md)" for s in ids]
        if kind == "Related":
            links[0] += f" (cites §{rows[ids[0]]['section']})"
        label = " · ".join(links) if links else f"See {', '.join(entry['children'])}"
        lines.append(f"| {key} | {entry['page']} | {kind} | {label} |")
    lines.append("")
(ROOT/"SECTIONS.md").write_text("\n".join(lines), encoding="utf-8")
