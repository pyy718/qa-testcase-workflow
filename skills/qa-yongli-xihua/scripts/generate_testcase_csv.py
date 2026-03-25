#!/usr/bin/env python3

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


HEADER = ["编号", "模块", "子模块", "测试点", "前置/输入", "预期结果", "优先级"]


def load_rows(spec_path: Path) -> list[dict[str, str]]:
    data = json.loads(spec_path.read_text(encoding="utf-8"))
    rows = data.get("rows")
    if not isinstance(rows, list) or not rows:
        raise SystemExit("spec.json 缺少 rows 数组")
    for idx, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise SystemExit(f"第 {idx} 行不是对象")
        missing = [key for key in HEADER if key not in row]
        if missing:
            raise SystemExit(f"第 {idx} 行缺少字段: {', '.join(missing)}")
    return rows


def write_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        for row in rows:
            writer.writerow([row[key] for key in HEADER])


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Chinese QA testcase CSV from JSON rows.")
    parser.add_argument("--spec", required=True, help="Path to JSON spec file")
    parser.add_argument("--out", required=True, help="Path to CSV output file")
    args = parser.parse_args()

    spec_path = Path(args.spec).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()

    rows = load_rows(spec_path)
    write_csv(rows, out_path)
    print(f"written {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
