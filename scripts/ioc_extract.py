#!/usr/bin/env python3
"""
IOC Extractor (original, safe utility)
- Extracts IPv4s, URLs, domains, emails, and hashes from text.
- Optional defang output for safe sharing in tickets/reports.

Usage:
  python ioc_extract.py --file sample.txt
  python ioc_extract.py --file sample.txt --defang
  cat sample.txt | python ioc_extract.py --defang
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

IPV4_RE = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
URL_RE = re.compile(r"\bhttps?://[^\s\"'<>]+", re.IGNORECASE)
EMAIL_RE = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")
MD5_RE = re.compile(r"\b[a-fA-F0-9]{32}\b")
SHA1_RE = re.compile(r"\b[a-fA-F0-9]{40}\b")
SHA256_RE = re.compile(r"\b[a-fA-F0-9]{64}\b")
DOMAIN_RE = re.compile(r"\b(?:(?!-)[A-Za-z0-9-]{1,63}\.)+(?:[A-Za-z]{2,})\b")


def defang(value: str) -> str:
    return (
        value.replace("http://", "hxxp://")
        .replace("https://", "hxxps://")
        .replace(".", "[.]")
        .replace("@", "[@]")
    )


def unique(items: list[str]) -> list[str]:
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def extract(text: str) -> dict[str, list[str]]:
    urls = unique(URL_RE.findall(text))
    emails = unique(EMAIL_RE.findall(text))
    ips = unique(IPV4_RE.findall(text))
    md5 = unique(MD5_RE.findall(text))
    sha1 = unique(SHA1_RE.findall(text))
    sha256 = unique(SHA256_RE.findall(text))

    # Domains: include URL/email domains, but avoid noisy plain tokens where possible.
    domains = []
    for url in urls:
        host = re.sub(r"^https?://", "", url, flags=re.IGNORECASE).split("/")[0].split(":")[0]
        if host:
            domains.append(host)
    for email in emails:
        domains.append(email.split("@", 1)[1])
    for d in DOMAIN_RE.findall(text):
        # skip IP-like fragments and file extensions noise
        if not IPV4_RE.fullmatch(d):
            domains.append(d)
    domains = [d for d in unique(domains) if "." in d]

    return {
        "ips": ips,
        "urls": urls,
        "domains": domains,
        "emails": emails,
        "md5": md5,
        "sha1": sha1,
        "sha256": sha256,
    }


def print_section(title: str, items: list[str], do_defang: bool) -> None:
    if not items:
        return
    print(f"\n[{title}] ({len(items)})")
    for item in items:
        print(defang(item) if do_defang else item)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract IOCs from text (SOC helper).")
    parser.add_argument("--file", "-f", help="Input text file path. If omitted, reads stdin.")
    parser.add_argument("--defang", action="store_true", help="Defang URLs/domains/emails/IP dots for safe sharing.")
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8", errors="ignore")
    else:
        text = sys.stdin.read()

    data = extract(text)
    print("=== IOC Extractor (safe) ===")
    print_section("IPv4", data["ips"], args.defang)
    print_section("URLs", data["urls"], args.defang)
    print_section("Domains", data["domains"], args.defang)
    print_section("Emails", data["emails"], args.defang)
    print_section("MD5", data["md5"], False)
    print_section("SHA1", data["sha1"], False)
    print_section("SHA256", data["sha256"], False)

    total = sum(len(v) for v in data.values())
    if total == 0:
        print("\nNo IOCs found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
