#!/usr/bin/env python3
"""Monthly re-check of the official sources behind the rules.

    python3 tools/check_sources.py

Fetches every source page in rules/sources.json, and reports a page that does not answer
with HTTP 200 or no longer contains one of its 'check' phrases (the fee or rule as
published). A missing phrase means a person must read the page again: the rule may have
changed, or only the wording or layout. Standard library only; one request per source.
"""
import html
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; dubai-property-rules source check; +https://github.com/taza-ae/dubai-property-rules)"


def norm(text):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = text.replace("’", "'").replace(" ", " ")
    return re.sub(r"\s+", " ", text)


def main():
    sources = json.load(open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8"))["sources"]
    problems = 0
    for sid, s in sources.items():
        if not s.get("check"):
            print("skip ", sid, "(no phrases to check)")
            continue
        try:
            req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                status, body = r.status, r.read().decode("utf-8", "replace")
        except Exception as e:  # network errors and HTTP errors alike
            print("FAIL ", sid, s["url"], "-", e)
            problems += 1
            continue
        text = norm(body)
        missing = [p for p in s["check"] if norm(p) not in text]
        if status != 200 or missing:
            problems += 1
            print("CHECK", sid, s["url"], "HTTP", status)
            for p in missing:
                print("      missing:", p)
        else:
            print("ok   ", sid)
    print("%d of %d sources need a person to read them" % (problems, len(sources)))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
