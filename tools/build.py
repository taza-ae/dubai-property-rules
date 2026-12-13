#!/usr/bin/env python3
"""Build the bundled copies of the rules and the flat CSV from rules/*.json.

    python3 tools/build.py          write python/dubai_property_rules/rules.json, js/rules.js, rules.csv
    python3 tools/build.py --check  fail if any of them is out of date, or a rule is malformed

Standard library only. Files are written only when their content changes.
"""
import csv
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = ["purchase", "mortgage", "rent", "golden_visa"]
REQUIRED = ["id", "title", "value", "unit", "applies_to", "effective_from", "effective_from_basis",
            "effective_to", "sources", "kind", "checked"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def load():
    sources = json.load(open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8"))["sources"]
    rules = []
    for t in TOPICS:
        doc = json.load(open(os.path.join(ROOT, "rules", t + ".json"), encoding="utf-8"))
        for r in doc["rules"]:
            rules.append(dict(r, topic=t))
    return sources, rules


def validate(sources, rules):
    errors = []
    seen = set()
    for r in rules:
        name = "%s (%s)" % (r.get("id"), r.get("effective_from"))
        for k in REQUIRED:
            if k not in r:
                errors.append("%s: missing %s" % (name, k))
        if (r.get("id"), r.get("effective_from")) in seen:
            errors.append("%s: duplicate id and start date" % name)
        seen.add((r.get("id"), r.get("effective_from")))
        for k in ("effective_from", "effective_to", "checked"):
            if r.get(k) is not None and not DATE.match(r[k]):
                errors.append("%s: %s is not YYYY-MM-DD" % (name, k))
        if r.get("kind") != "primary":
            errors.append("%s: only primary sources belong in rules/" % name)
        if not r.get("sources"):
            errors.append("%s: no source" % name)
        for s in r.get("sources", []):
            if s.get("id") not in sources:
                errors.append("%s: unknown source %s" % (name, s.get("id")))
    for sid, s in sources.items():
        if not s.get("url", "").startswith("https://"):
            errors.append("source %s: url must be https" % sid)
    return errors


def flat(value):
    return value if isinstance(value, (int, float, str)) or value is None else json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def outputs(sources, rules):
    bundle = {"name": "dubai-property-rules", "version": "1.0.0",
              "credit": "Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0",
              "rules": rules, "sources": sources}
    text = json.dumps(bundle, ensure_ascii=False, indent=1) + "\n"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["topic", "id", "title", "value", "unit", "effective_from", "effective_to", "sources", "source_urls", "checked"])
    for r in rules:
        w.writerow([r["topic"], r["id"], r["title"], flat(r["value"]), r["unit"], r["effective_from"] or "",
                    r["effective_to"] or "", "; ".join("%s (%s)" % (s["id"], s["where"]) for s in r["sources"]),
                    " ".join(sources[s["id"]]["url"] for s in r["sources"]), r["checked"]])
    head = "// Built by tools/build.py from rules/*.json. Do not edit by hand.\n"
    md = ["# Sources", "",
          "Every official source behind the rules, with the rules it backs. Built by `tools/build.py` from",
          "[`rules/sources.json`](rules/sources.json); do not edit by hand. The text of a law in Arabic prevails over its",
          "English translation. An archived copy is listed only where the Internet Archive holds a copy that shows the same",
          "figures as the live page did when we read it.", ""]
    for sid, s in sources.items():
        backs = sorted({r["id"] for r in rules if any(x["id"] == sid for x in r["sources"])})
        md.append("## %s" % s["title"])
        md.append("")
        md.append("- Publisher: %s" % s["publisher"])
        md.append("- Official page: <%s>" % s["url"])
        if s.get("pdf"):
            md.append("- PDF: <%s>" % s["pdf"])
        if s.get("archive"):
            md.append("- Archived copy (%s): <%s>" % (s["archive_date"], s["archive"]))
        if s.get("doc_date"):
            md.append("- Date of the document: %s" % s["doc_date"])
        md.append("- Language: %s" % s["language"])
        md.append("- Last read: %s" % s["checked"])
        md.append("- Backs: %s" % (", ".join("`%s`" % b for b in backs) or "none"))
        md.append("")
    return {
        "SOURCES.md": "\n".join(md),
        "python/dubai_property_rules/rules.json": text,
        "js/rules.js": head + "export default " + text.rstrip("\n") + ";\n",
        "rules.csv": buf.getvalue(),
    }


def main():
    check = "--check" in sys.argv
    sources, rules = load()
    errors = validate(sources, rules)
    stale = []
    for path, content in outputs(sources, rules).items():
        full = os.path.join(ROOT, path)
        old = open(full, encoding="utf-8").read() if os.path.exists(full) else None
        if old != content:
            if check:
                stale.append(path)
            else:
                open(full, "w", encoding="utf-8").write(content)
                print("wrote", path)
    for e in errors:
        print("ERROR", e)
    for s in stale:
        print("OUT OF DATE", s, "(run python3 tools/build.py)")
    print("%d rules, %d sources" % (len(rules), len(sources)))
    sys.exit(1 if errors or stale else 0)


if __name__ == "__main__":
    main()
