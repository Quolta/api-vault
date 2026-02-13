"""Scrape public-apis/public-apis README into structured JSON."""

import json
import re
import urllib.request
from datetime import date
from pathlib import Path

RAW_URL = "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md"
OUT_DIR = Path(__file__).resolve().parent.parent / "data"
PKG_DIR = Path(__file__).resolve().parent.parent / "api_vault" / "data"


def fetch_readme():
    with urllib.request.urlopen(RAW_URL) as r:
        return r.read().decode("utf-8")


def parse(md: str) -> dict:
    categories = {}
    current_cat = None
    # Match table rows: | [Name](url) | Desc | Auth | HTTPS | CORS |
    row_re = re.compile(
        r"\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|"  # name + url
        r"\s*([^|]*)\|"                          # description
        r"\s*([^|]*)\|"                          # auth
        r"\s*([^|]*)\|"                          # https
        r"\s*([^|]*)\|"                          # cors
    )

    for line in md.splitlines():
        # Category headers: ### Category Name
        if line.startswith("### "):
            current_cat = line[4:].strip()
            if current_cat not in categories:
                categories[current_cat] = []
            continue

        if current_cat is None:
            continue

        m = row_re.match(line)
        if m:
            name, url, desc, auth, https_, cors = (s.strip() for s in m.groups())
            # Clean auth field (remove backticks)
            auth = auth.replace("`", "").strip() or "No"
            categories[current_cat].append({
                "name": name,
                "description": desc,
                "auth": auth,
                "https": https_.lower() == "yes",
                "cors": cors.strip().rstrip("|").strip(),
                "url": url,
            })

    return categories


def main():
    print("Fetching README...")
    md = fetch_readme()
    print("Parsing APIs...")
    categories = parse(md)

    total = sum(len(v) for v in categories.values())
    result = {
        "categories": categories,
        "meta": {
            "total": total,
            "category_count": len(categories),
            "scraped_at": str(date.today()),
        },
    }

    # Write to both data/ and api_vault/data/
    for out_dir in [OUT_DIR, PKG_DIR]:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "apis.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"Wrote {total} APIs across {len(categories)} categories -> {out_file}")


if __name__ == "__main__":
    main()
