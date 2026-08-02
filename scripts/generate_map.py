#!/usr/bin/env python3
"""data/elements.csv・data/connections.csv から docs/map.md の mermaid flowchart を生成する。"""

import argparse
import csv
from pathlib import Path

CATEGORY_ORDER = ["きっかけ", "状態", "圧力", "行動", "困難", "介入", "回復"]

CATEGORY_CLASS = {
    "きっかけ": "trigger",
    "状態": "buffer",
    "圧力": "pressure",
    "行動": "danger",
    "困難": "lock",
    "介入": "intervention",
    "回復": "recovery",
}

CLASS_DEF = {
    "trigger": "fill:#eef2ff,stroke:#6366f1,color:#111827",
    "buffer": "fill:#f3f4f6,stroke:#6b7280,color:#111827",
    "pressure": "fill:#fff7ed,stroke:#f97316,color:#111827",
    "danger": "fill:#fef2f2,stroke:#ef4444,color:#111827",
    "lock": "fill:#7f1d1d,stroke:#450a0a,color:#ffffff",
    "intervention": "fill:#ecfdf5,stroke:#10b981,color:#111827",
    "recovery": "fill:#eff6ff,stroke:#3b82f6,color:#111827",
}

DOTTED_RELATIONS = {"回避", "回復"}
LABELED_EVIDENCE = {"実測", "構成比", "関連"}


def escape_label(text):
    text = (text or "").replace('"', "#quot;")
    return text.replace("\n", " ").strip()


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def category_sort_key(category):
    if category in CATEGORY_ORDER:
        return (0, CATEGORY_ORDER.index(category))
    return (1, category)


def build_subgraphs(elements):
    by_category = {}
    for row in elements:
        by_category.setdefault(row["category"], []).append(row)

    lines = []
    for category in sorted(by_category, key=category_sort_key):
        subgraph_id = f"S_{CATEGORY_CLASS.get(category, category)}"
        lines.append(f'  subgraph {subgraph_id}["{escape_label(category)}"]')
        for row in by_category[category]:
            label = escape_label(row["label"])
            lines.append(f'    {row["id"]}["{label}"]')
        lines.append("  end")
        lines.append("")
    return lines


def build_edges(connections):
    lines = []
    for row in connections:
        relation = row["relation_type"]
        evidence = row["evidence_type"]
        dotted = relation in DOTTED_RELATIONS
        show_label = evidence in LABELED_EVIDENCE
        label = escape_label(row.get("label", ""))

        if dotted:
            arrow = f'-. "{label}" .->' if show_label and label else "-.->"
        else:
            arrow = f"-->|{label}|" if show_label and label else "-->"

        lines.append(f'  {row["from"]} {arrow} {row["to"]}')
    return lines


def build_class_assignments(elements):
    by_category = {}
    for row in elements:
        by_category.setdefault(row["category"], []).append(row["id"])

    lines = []
    for category in sorted(by_category, key=category_sort_key):
        class_name = CATEGORY_CLASS.get(category)
        if class_name is None:
            continue
        ids = ",".join(by_category[category])
        lines.append(f"  class {ids} {class_name};")
    return lines


def generate(elements, connections):
    lines = []
    lines.append("# 人生防災マップ(自動生成)")
    lines.append("")
    lines.append(
        "> このファイルは自動生成です。編集は `data/` のCSVと "
        "`scripts/generate_map.py` へ行ってください。"
    )
    lines.append("")
    lines.append(
        "データの正本は `data/elements.csv`・`data/connections.csv` です。"
    )
    lines.append("")
    lines.append("```mermaid")
    lines.append("flowchart LR")
    lines.extend(build_subgraphs(elements))
    lines.extend(build_edges(connections))
    lines.append("")
    for class_name, style in CLASS_DEF.items():
        lines.append(f"  classDef {class_name} {style};")
    lines.append("")
    lines.extend(build_class_assignments(elements))
    lines.append("```")
    lines.append("")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent.parent
    parser.add_argument(
        "--elements", default=str(root / "data" / "elements.csv"),
        help="ノードCSVのパス(既定: data/elements.csv)",
    )
    parser.add_argument(
        "--connections", default=str(root / "data" / "connections.csv"),
        help="エッジCSVのパス(既定: data/connections.csv)",
    )
    parser.add_argument(
        "--output", default=str(root / "docs" / "map.md"),
        help="出力先Markdownのパス(既定: docs/map.md)",
    )
    args = parser.parse_args()

    elements = read_csv(args.elements)
    connections = read_csv(args.connections)
    output_text = generate(elements, connections)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output_text, encoding="utf-8")
    print(f"生成しました: {output_path} (ノード{len(elements)}件・エッジ{len(connections)}件)")


if __name__ == "__main__":
    main()
