"""api_vault — A curated library of 1,400+ public APIs."""

from .catalog import API, all_apis, categories, get, meta, search
from .client import test_call

__all__ = ["API", "all_apis", "categories", "get", "meta", "search", "test_call"]
