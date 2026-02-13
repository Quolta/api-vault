"""API catalog: data model, loading, and search."""

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class API:
    name: str
    description: str
    auth: str
    https: bool
    cors: str
    url: str
    category: str

    def __str__(self):
        return f"{self.name} — {self.description} (auth: {self.auth})"


_DATA_FILE = Path(__file__).parent / "data" / "apis.json"
_cache: list[API] | None = None
_cat_cache: dict[str, list[API]] | None = None


def _load() -> tuple[list[API], dict[str, list[API]]]:
    global _cache, _cat_cache
    if _cache is not None:
        return _cache, _cat_cache

    with open(_DATA_FILE, encoding="utf-8") as f:
        raw = json.load(f)

    apis = []
    by_cat = {}
    for cat_name, entries in raw["categories"].items():
        cat_list = []
        for e in entries:
            api = API(
                name=e["name"],
                description=e["description"],
                auth=e["auth"],
                https=e["https"],
                cors=e["cors"],
                url=e["url"],
                category=cat_name,
            )
            apis.append(api)
            cat_list.append(api)
        by_cat[cat_name] = cat_list

    _cache = apis
    _cat_cache = by_cat
    return apis, by_cat


def all_apis() -> list[API]:
    return _load()[0]


def categories() -> list[str]:
    return sorted(_load()[1].keys())


def get(name: str) -> API | None:
    for api in all_apis():
        if api.name.lower() == name.lower():
            return api
    return None


def search(
    query: str = "",
    category: str | None = None,
    auth: str | None = None,
) -> list[API]:
    apis, by_cat = _load()

    if category:
        # Case-insensitive category match
        matched_cat = None
        for c in by_cat:
            if c.lower() == category.lower():
                matched_cat = c
                break
        results = by_cat.get(matched_cat, []) if matched_cat else []
    else:
        results = apis

    if auth:
        auth_l = auth.lower()
        results = [a for a in results if a.auth.lower() == auth_l]

    if query:
        q = query.lower()
        results = [
            a for a in results
            if q in a.name.lower() or q in a.description.lower()
        ]

    return results


def meta() -> dict:
    with open(_DATA_FILE, encoding="utf-8") as f:
        return json.load(f)["meta"]
