#!/usr/bin/env python3
"""Regenerate dashboard/index.html from data/papers.csv."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "papers.csv"
OUT_PATH = ROOT / "dashboard" / "index.html"

TEMPLATE = (ROOT / "dashboard" / "template.html").read_text(encoding="utf-8")


def main() -> None:
    with CSV_PATH.open(encoding="utf-8") as f:
        papers = list(csv.DictReader(f))
    papers_json = json.dumps(papers, ensure_ascii=False)
    html = TEMPLATE.replace("/*__PAPERS_JSON__*/", papers_json)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(html, encoding="utf-8")
    (ROOT / "dashboard" / "papers.json").write_text(
        json.dumps(papers, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Wrote {OUT_PATH} ({len(papers)} papers)")


if __name__ == "__main__":
    main()
