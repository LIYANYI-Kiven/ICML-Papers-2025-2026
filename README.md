# ICML Papers & Abstracts (2025–2026)

A reproducible collection of bibliographic metadata and abstracts for the **main-conference proceedings** of ICML 2025 and ICML 2026.

**Official sources**
- ICML 2025 — [PMLR Volume 267](https://proceedings.mlr.press/v267/)
- ICML 2026 — [PMLR Volume 306](https://proceedings.mlr.press/v306/)

## Scope

This repository covers papers listed in the official PMLR proceedings volumes:
- ICML 2025: PMLR Volume 267
- ICML 2026: PMLR Volume 306

It does not silently mix in workshops, preprints, rejected submissions, or papers from other tracks. The official PMLR record is the source of truth.

## Repository layout

```text
.
├── data/
│   ├── papers.json          # Complete records, including abstracts
│   ├── papers.csv           # Flat export for spreadsheet / analysis
│   └── README.md
├── scripts/
│   └── collect_pmlr.py      # Fetches and parses official PMLR BibTeX
├── .github/workflows/
│   └── update-papers.yml    # Manual and scheduled refresh
├── README.md
├── README_CN.md
├── CITATION.cff
└── requirements.txt
```

## Quick start

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
python scripts/collect_pmlr.py
```

The collector downloads each volume's official BibTeX file and extracts paper metadata and abstracts. It writes UTF-8 JSON and CSV files under `data/`.

## Initial collection snapshot

The first successful official-source synchronization collected **9,882 papers**:
- ICML 2025 / PMLR 267: **3,330** records
- ICML 2026 / PMLR 306: **6,552** records

All 9,882 records contained an abstract in the official PMLR BibTeX files during this collection. The automated validation found no duplicate paper IDs and no missing titles, authors, abstracts, PMLR page links, or PDF links.

## Data fields

Each record contains (where supplied by PMLR): paper ID, year, conference, PMLR volume, readable title plus original BibTeX title, authors, original abstract markup plus plain-text abstract, page range, official PMLR page, PDF URL, OpenReview URL, BibTeX source URL, and retrieval timestamp.

Missing source fields are left empty; they are not inferred.

## Refresh schedule

A GitHub Actions workflow supports manual runs and a weekly refresh. The workflow commits changed data files automatically.

## Licensing and attribution

The PMLR publication agreement grants the public a **Creative Commons Attribution 4.0 International (CC BY 4.0)** license in the article and requires attribution to the original proceedings publication plus a hyperlink to the PMLR paper page. See the [PMLR publication agreement](https://proceedings.mlr.press/pmlr-license-agreement.html).

Abstracts in this collection are reproduced from the official PMLR BibTeX records. Each record retains its original paper URL and source BibTeX URL so that users can verify and attribute the source. The repository's scripts and data-processing code are licensed under MIT; that code license does not replace the source license applicable to individual papers.

If a particular record has a different or additional rights notice, follow the paper-specific notice and contact the maintainers before reuse.

## Corrections

Please open an issue with the PMLR paper URL and the corrected field. Do not submit speculative corrections without a primary source.
