"""Lightweight HTTP client for testing API endpoints."""

import requests


def test_call(url: str, method: str = "GET", timeout: int = 10) -> dict:
    """Make a test request to an API endpoint. Returns status + preview."""
    try:
        resp = requests.request(method, url, timeout=timeout)
        body = resp.text[:500]
        return {
            "status_code": resp.status_code,
            "content_type": resp.headers.get("Content-Type", "unknown"),
            "body_preview": body,
            "ok": resp.ok,
        }
    except requests.RequestException as e:
        return {
            "status_code": None,
            "content_type": None,
            "body_preview": None,
            "ok": False,
            "error": str(e),
        }
