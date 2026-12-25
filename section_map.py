"""Map edition-specific section numbers to citations or explicitly related tasks."""
import csv
from pathlib import Path


def section_map(rows):
    sections = {}
    with Path(__file__).with_name("sections.tsv").open(encoding="utf-8") as f:
        for entry in csv.DictReader(f, delimiter="\t"):
            key, page, link = entry["section"], int(entry["page"]), entry["related"]
            if key in sections or not 1 <= page <= 509:
                raise ValueError(f"Invalid section or page at {key}")
            sections[key] = dict(page=page, related=None if link == "-" else link,
                                 direct=[], children=[])
            parent = key.rpartition(".")[0]
            if parent:
                if parent not in sections:
                    raise ValueError(f"Missing parent for {key}")
                sections[parent]["children"].append(key)

    for sid, row in rows.items():
        if row["section"] not in sections:
            raise ValueError(f"Unknown citation for {sid}")
        sections[row["section"]]["direct"].append(sid)
    for key, item in sections.items():
        if item["related"]:
            if item["related"] not in rows or item["direct"] or item["children"]:
                raise ValueError(f"Check related mapping for {key}")
        elif not item["direct"] and not item["children"]:
            raise ValueError(f"Section {key} has no route")
    return sections


def lookup(rows, query):
    sections = section_map(rows)
    key = query.removeprefix("§").strip()
    if key not in sections:
        raise ValueError("Unknown section. Use the numbers in SECTIONS.md, for example 2.1.1.1")
    lines = []
    for number, item in sections.items():
        if number != key and not number.startswith(key + "."):
            continue
        lines.append(f"§{number} · PDF {item['page']}")
        for sid in item["direct"]:
            lines.append(f"  Cited: {sid} — {rows[sid]['title']}")
        sid = item["related"]
        if sid:
            lines.append(f"  Related: {sid} — {rows[sid]['title']} (cites §{rows[sid]['section']})")
    return "\n".join(lines)
