#!/usr/bin/env python3
"""
IndexNow batch submit — Bing + Yandex
Reads URLS, INDEXNOW_KEY, INDEXNOW_HOST from indexing_api.py.
No quota limit (Bing: 10,000 URLs/day); safe to run any time.
"""

import json
import urllib.request
import urllib.error
import sys

from indexing_api import URLS, INDEXNOW_KEY, INDEXNOW_HOST

ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://www.bing.com/indexnow",
    "https://yandex.com/indexnow",
]

KEY_LOCATION = f"https://{INDEXNOW_HOST}/{INDEXNOW_KEY}.txt"

# IndexNow accepts up to 10,000 URLs per request
urls = list(dict.fromkeys(URLS))  # deduplicate, preserve order

payload = json.dumps({
    "host": INDEXNOW_HOST,
    "key": INDEXNOW_KEY,
    "keyLocation": KEY_LOCATION,
    "urlList": urls,
}, ensure_ascii=False).encode("utf-8")

print(f"IndexNow — {len(urls)} URL gönderiliyor...")
print(f"  key: {INDEXNOW_KEY}")
print(f"  keyLocation: {KEY_LOCATION}\n")

for endpoint in ENDPOINTS:
    req = urllib.request.Request(
        endpoint,
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"  ✓  {endpoint}  →  HTTP {resp.status}")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:300]
        print(f"  ✗  {endpoint}  →  HTTP {e.code}: {body}")
    except Exception as e:
        print(f"  ✗  {endpoint}  →  {e}")

print("\nTamamlandı.")
