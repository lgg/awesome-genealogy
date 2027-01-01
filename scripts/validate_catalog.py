#!/usr/bin/env python3
"""Check genealogy-specific catalog invariants; Markdown links belong to Linkguard."""
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = (
    "Applications", "Web and Self-Hosted Applications",
    "Hosted Trees and Research Services", "Visualization and Publishing",
    "Research and Transcription", "Geographic and Reference Resources",
    "Libraries and Developer Tools", "GEDCOM and Data Standards",
    "APIs and Open Data", "Archives and Records", "Genetic Genealogy",
    "Historical Projects", "Related Awesome Lists",
)
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)\s]+)\) - (.+)$")
LABELS = re.compile(r"^(?:\x60Open Source\x60 )?\x60(?:Free|Freemium)\x60 — \S")
RELATED = SECTIONS[-1]


def canonical_url(url):
    """Match equivalent primary URLs without collapsing distinct pages or fragments."""
    parts = urlsplit(url)
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    scheme = parts.scheme.lower()
    if host in {"github.com", "www.github.com"}:
        host = "github.com"
        scheme = "https"
        segments = path.split("/")
        if len(segments) >= 3:
            segments[1] = segments[1].lower()
            segments[2] = segments[2].lower().removesuffix(".git")
            path = "/".join(segments)
    return parts._replace(scheme=scheme, netloc=host, path=path).geturl()


def validate(content):
    errors = []
    sections = []
    counts = dict.fromkeys(SECTIONS, 0)
    names, urls = {}, {}
    section = None
    for number, line in enumerate(content.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            sections.append(section)
        if section not in counts or not line.startswith("- "):
            continue
        match = ENTRY.fullmatch(line)
        if not match:
            errors.append(f"README.md:{number}: expected a catalog entry")
            continue
        name, url, description = match.groups()
        counts[section] += 1
        if section != RELATED and not LABELS.match(description):
            errors.append(f"README.md:{number}: expected Free or Freemium label (optional Open Source)")
        if not description.endswith("."):
            errors.append(f"README.md:{number}: description must end with a period")
        for value, seen, kind in (
            (name.strip().casefold(), names, "name"),
            (canonical_url(url), urls, "URL"),
        ):
            if value in seen:
                errors.append(f"README.md:{number}: duplicate {kind} (first at line {seen[value]}): {value}")
            else:
                seen[value] = number
    if sections != ["Contents", "Resource Labels", *SECTIONS]:
        errors.append("README.md: catalog section headings/order differ from the expected structure")
    for section, count in counts.items():
        if not count:
            errors.append(f"README.md: empty catalog section: {section}")
    return errors, sum(counts.values())


def main():
    errors, count = validate((ROOT / "README.md").read_text(encoding="utf-8"))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {count} catalog entries; {len(errors)} error(s).")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
