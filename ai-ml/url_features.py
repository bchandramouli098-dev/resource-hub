#!/usr/bin/env python3
"""
Simple URL risk feature extractor (defensive ML/SOC practice).
No network calls. It only extracts features you can feed into a model/rule.

Usage:
  python scripts/url_features.py "https://example.com/login?user=admin"
"""
from __future__ import annotations
import re
import sys
from urllib.parse import urlparse

SUSPICIOUS_WORDS = ["login", "verify", "update", "secure", "account", "signin", "bank", "gift"]


def extract(url: str) -> dict:
    p = urlparse(url.strip())
    host = p.netloc.lower()
    path = (p.path or "").lower()
    query = (p.query or "").lower()
    full = url.lower()
    return {
        "url": url,
        "host": host,
        "scheme": p.scheme,
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(path),
        "dot_count": host.count("."),
        "hyphen_count": host.count("-"),
        "digit_count": sum(c.isdigit() for c in url),
        "has_at": "@" in url,
        "has_ip_host": bool(re.fullmatch(r"\d+\.\d+\.\d+\.\d+", host)),
        "https": p.scheme == "https",
        "suspicious_word_hits": [w for w in SUSPICIOUS_WORDS if w in full],
        "suspicious_word_count": sum(1 for w in SUSPICIOUS_WORDS if w in full),
        "query_param_count": 0 if not query else query.count("&") + 1,
    }


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python url_features.py <url>")
        return 1
    feats = extract(sys.argv[1])
    for k, v in feats.items():
        print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
