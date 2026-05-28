# Literature PDF Downloader Skill

> A Codex skill for downloading academic papers, supplementary files, and image-rich attachments with consistent literature-library naming.

![Codex Skill](https://img.shields.io/badge/Codex-Skill-6f42c1)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776ab)
![Privacy](https://img.shields.io/badge/privacy-no%20credential%20extraction-brightgreen)

## What It Does

This skill helps Codex handle literature-download tasks end to end:

- Finds the paper from a DOI, title, screenshot, or publisher page.
- Downloads the main PDF from official or institution-accessible sources.
- Downloads all listed supporting files, including supplementary PDFs, figures, tables, data archives, protocols, and videos.
- Checks downloaded PDFs for parseability, page count, first-page text, and embedded images.
- Renames files with a compact research-library convention.

## Naming Convention

Main papers use:

```text
<year><journal-abbrev> <concise Chinese topic>.pdf
```

Examples:

```text
2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态.pdf
2025Nat Commun 衰老卒中单细胞脑血免疫图谱.pdf
2023Sci Immunol 硬脑膜静脉窦周围MHCII巨噬细胞.pdf
```

Supporting files use:

```text
SI-<main-paper-basename>-s001.pdf
SI-<main-paper-basename>-s002-figures.pdf
SI-<main-paper-basename>-s003-table.xlsx
SI-<main-paper-basename>-s004-data.zip
```

Journal names are abbreviated, for example:

| Full journal | Filename abbreviation |
| --- | --- |
| Advanced Science | Adv Sci |
| Nature Communications | Nat Commun |
| Cell Reports | Cell Rep |
| Science Immunology | Sci Immunol |
| Journal of Experimental Medicine | JEM |

See [`references/naming-style.md`](references/naming-style.md) for the full naming guide.

## Installation

Copy this folder into your Codex skills directory:

```powershell
Copy-Item -Recurse . "$env:CODEX_HOME\skills\literature-pdf-downloader"
```

If `CODEX_HOME` is not set, copy it into your Codex user skills folder manually.

## Usage

Invoke it naturally:

```text
下载这篇文献，附件也下
```

Or explicitly:

```text
Use $literature-pdf-downloader to download this paper and all supplementary files.
```

You can provide a DOI, title, article URL, or screenshot.

## Privacy And Access

The skill is designed to use legitimate open-access or institution-accessible routes.

When a publisher or institution login is required, Codex should ask the user to complete login in the browser and then use the already signed-in browser session or downloaded/cache files. It should not read, export, reveal, request, or automate extraction of saved browser credentials.

## PDF Inspection Helper

The bundled helper checks whether a PDF is valid and whether it contains embedded images:

```powershell
python scripts\inspect_pdf.py "paper.pdf"
```

Example output:

```json
{
  "ok": true,
  "page_count": 24,
  "image_count": 8,
  "has_images": true
}
```

The script prefers `pdfplumber` and falls back to PyMuPDF if available.

## Repository Layout

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── naming-style.md
└── scripts/
    └── inspect_pdf.py
```

