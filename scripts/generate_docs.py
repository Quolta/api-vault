"""Generate a Markdown API catalog from apis.json."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "apis.json"
OUT_FILE = Path(__file__).resolve().parent.parent / "docs" / "API_CATALOG.md"


def main():
    with open(DATA_FILE, encoding="utf-8") as f:
        data = json.load(f)

    cats = data["categories"]
    meta = data["meta"]
    lines = []

    lines.append(f"# API Catalog")
    lines.append(f"> {meta['total']} public APIs across {meta['category_count']} categories")
    lines.append(f"> Auto-generated from [public-apis/public-apis](https://github.com/public-apis/public-apis) on {meta['scraped_at']}")
    lines.append("")

    # Table of contents
    lines.append("## Table of Contents")
    for cat in sorted(cats.keys()):
        anchor = cat.lower().replace(" ", "-").replace("&", "").replace("--", "-")
        lines.append(f"- [{cat}](#{anchor}) ({len(cats[cat])})")
    lines.append("")

    # Category sections
    for cat in sorted(cats.keys()):
        lines.append(f"## {cat}")
        lines.append("")
        lines.append("| API | Description | Auth | HTTPS | CORS | Link |")
        lines.append("|-----|-------------|------|-------|------|------|")
        for api in cats[cat]:
            https = "Yes" if api["https"] else "No"
            link = f"[Link]({api['url']})"
            lines.append(f"| {api['name']} | {api['description']} | {api['auth']} | {https} | {api['cors']} | {link} |")
        lines.append("")

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Generated {OUT_FILE} ({meta['total']} APIs)")


if __name__ == "__main__":
    main()
