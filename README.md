# api-vault

A curated, searchable library of **1,425+ public APIs** across 51 categories — scraped from [public-apis/public-apis](https://github.com/public-apis/public-apis).

Includes a **Python package**, **CLI tool**, and **Markdown reference**.

## Install

```bash
pip install git+https://github.com/Quolta/api-vault.git
```

Or clone and install locally:

```bash
git clone https://github.com/Quolta/api-vault.git
cd api-vault
pip install -e .
```

## CLI Usage

```bash
# List all 51 categories
api-vault categories

# Search by keyword
api-vault search weather

# Filter by auth type
api-vault search weather --auth No

# List all APIs in a category
api-vault list --category Finance

# Get details for a specific API
api-vault info "Cat Facts"

# Live-test an API endpoint
api-vault test "Open-Meteo"
```

## Python Usage

```python
from api_vault import search, get, categories, test_call

# Search APIs
results = search("weather", auth="No")
for api in results:
    print(f"{api.name} — {api.url}")

# Get a specific API
api = get("Cat Facts")
print(api.url)

# List categories
print(categories())

# Test an endpoint
result = test_call("https://catfact.ninja/fact")
print(result["status_code"], result["body_preview"])
```

## Browsing

See [docs/API_CATALOG.md](docs/API_CATALOG.md) for a full browsable catalog.

## Data

All API data lives in `data/apis.json`. Re-scrape anytime:

```bash
python scripts/scrape.py
python scripts/generate_docs.py
```

## License

MIT
