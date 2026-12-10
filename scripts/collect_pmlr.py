#!/usr/bin/env python3
"""Collect ICML 2025/2026 paper metadata and abstracts from official PMLR BibTeX."""

from __future__ import annotations

import csv
import html
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import bibtexparser
from bibtexparser.bparser import BibTexParser

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
VOLUMES = {
    2025: {
        "volume": 267,
        "conference": "Proceedings of the 42nd International Conference on Machine Learning",
        "index_url": "https://proceedings.mlr.press/v267/",
    },
    2026: {
        "volume": 306,
        "conference": "Proceedings of the 43rd International Conference on Machine Learning",
        "index_url": "https://proceedings.mlr.press/v306/",
    },
}
USER_AGENT = "ICML-Papers-2025-2026/1.0 (academic metadata collection; source attribution preserved)"
FIELDS = [
    "paper_id", "year", "conference", "pmlr_volume", "title", "title_bibtex",
    "authors", "abstract", "abstract_text", "pages", "pmlr_url", "pdf_url",
    "openreview_url", "software_url", "bibtex_source_url", "abstract_status",
    "retrieved_at",
]


class AbstractTextExtractor(HTMLParser):
    """Extract readable text while preserving simple paragraph/list boundaries."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"p", "div", "br", "li"}:
            self.parts.append(" ")
        if tag == "li":
            self.parts.append("- ")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"p", "div", "li"}:
            self.parts.append(" ")

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def download_text(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def clean_value(value: Any) -> str:
    if value is None:
        return ""
    value = html.unescape(str(value))
    return re.sub(r"\s+", " ", value).strip()


def display_title(title_bibtex: str) -> str:
    """Remove BibTeX capitalization-protection braces without altering TeX math."""
    result = title_bibtex
    pattern = re.compile(r"\{([^{}]*)\}")
    for _ in range(10):
        updated = pattern.sub(
            lambda match: match.group(1)
            if not any(char in match.group(1) for char in ("\\", "$", "^", "_"))
            else match.group(0),
            result,
        )
        if updated == result:
            break
        result = updated
    return result


def abstract_as_plain_text(abstract: str) -> str:
    parser = AbstractTextExtractor()
    parser.feed(abstract)
    parser.close()
    return re.sub(r"\s+", " ", " ".join(parser.parts)).strip()


def parse_authors(value: str) -> list[str]:
    if not value:
        return []
    return [clean_value(author) for author in re.split(r"\s+and\s+", value) if author.strip()]


def normalize_url(value: str, field: str = "") -> str:
    value = clean_value(value)
    if not value:
        return ""
    if field == "openreview" and not value.startswith(("http://", "https://")):
        return f"https://openreview.net/forum?id={value}"
    return value


def parse_volume(year: int, info: dict[str, Any], retrieved_at: str) -> list[dict[str, Any]]:
    volume = info["volume"]
    bib_url = f"https://proceedings.mlr.press/v{volume}/assets/bib/bibliography.bib"
    bib_text = download_text(bib_url)

    parser = BibTexParser(common_strings=True)
    parser.ignore_nonstandard_types = False
    database = bibtexparser.loads(bib_text, parser=parser)

    records: list[dict[str, Any]] = []
    for entry in database.entries:
        entry_type = clean_value(entry.get("ENTRYTYPE", "")).lower()
        if entry_type not in {"inproceedings", "conference"}:
            continue

        title_bibtex = clean_value(entry.get("title"))
        if not title_bibtex:
            continue

        authors = parse_authors(clean_value(entry.get("author")))
        paper_id = clean_value(entry.get("ID") or entry.get("id"))
        pmlr_url = normalize_url(entry.get("url", ""))
        if not pmlr_url and paper_id:
            slug = paper_id.removeprefix(f"pmlr-v{volume}-")
            pmlr_url = f"https://proceedings.mlr.press/v{volume}/{slug}.html"

        abstract = clean_value(entry.get("abstract"))
        pdf_url = normalize_url(entry.get("pdf", ""))
        openreview_url = normalize_url(entry.get("openreview", ""), "openreview")
        software_url = normalize_url(entry.get("software", ""))

        records.append({
            "paper_id": paper_id,
            "year": year,
            "conference": clean_value(entry.get("booktitle")) or info["conference"],
            "pmlr_volume": volume,
            "title": display_title(title_bibtex),
            "title_bibtex": title_bibtex,
            "authors": authors,
            "abstract": abstract,
            "abstract_text": abstract_as_plain_text(abstract),
            "pages": clean_value(entry.get("pages")),
            "pmlr_url": pmlr_url or info["index_url"],
            "pdf_url": pdf_url,
            "openreview_url": openreview_url,
            "software_url": software_url,
            "bibtex_source_url": bib_url,
            "abstract_status": "available" if abstract else "missing_in_official_bibtex",
            "retrieved_at": retrieved_at,
        })

    if not records:
        raise RuntimeError(
            f"No paper entries parsed for {year} from {bib_url}. "
            "The official BibTeX format may have changed; refusing to overwrite the dataset."
        )
    return records


def write_outputs(records: list[dict[str, Any]]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    records.sort(key=lambda row: (row["year"], row["title"].casefold()))

    json_path = DATA_DIR / "papers.json"
    json_path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    csv_path = DATA_DIR / "papers.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            row = dict(record)
            row["authors"] = "; ".join(record["authors"])
            writer.writerow(row)


def main() -> int:
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    all_records: list[dict[str, Any]] = []

    for year, info in VOLUMES.items():
        print(f"Collecting ICML {year} (PMLR {info['volume']}) ...", flush=True)
        records = parse_volume(year, info, retrieved_at)
        print(f"  parsed {len(records)} paper records", flush=True)
        all_records.extend(records)

    ids = [record["paper_id"] for record in all_records if record["paper_id"]]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate paper IDs detected; refusing to write potentially inconsistent data.")

    missing = sum(record["abstract_status"] != "available" for record in all_records)
    if missing:
        print(f"WARNING: {missing} records have no abstract in the official BibTeX.", file=sys.stderr)

    write_outputs(all_records)
    print(f"Wrote {len(all_records)} records; {missing} abstracts missing in official BibTeX.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
