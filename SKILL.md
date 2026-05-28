---
name: literature-pdf-downloader
description: Use when the user asks to download academic papers, literature PDFs, journal articles, supplementary information, attachments, SI files, figure supplements, or image-containing appendices, especially when files should follow the user's Chinese literature-library naming convention with year, abbreviated journal name, and concise Chinese topic.
---

# Literature PDF Downloader

## Overview

Download the main paper PDF plus every attachment listed on the article page, then rename files using the user's local literature-library convention.

Use this skill for requests like "下载这篇文献", "下载附件", "把补充材料也下了", "下载有图片的附件", or when a paper DOI/title/screenshot is provided.

## Workflow

1. Identify the article from DOI, title, screenshot, pasted metadata, or publisher page.
2. Prefer official publisher links and legal open-access/institution-access sources. Use Crossref, PubMed, publisher metadata, and article HTML to confirm title, year, journal, DOI, and attachment list.
3. Save all downloaded papers, attachments, and helper outputs on the user's configured non-system drive. Default to a D-drive literature-downloads folder unless the user explicitly names another destination for that request.
4. Download the main PDF. If direct download is blocked by Cloudflare, SSO, or institution login:
   - Open the article or PDF link in the user's normal Chrome profile.
   - Ask the user to complete any institution or publisher login in the browser.
   - Use only the already signed-in browser session, downloads, or cache after the user has logged in.
   - Never read, export, reveal, request, or automate extraction of saved browser credentials.
   - After login, use browser downloads or cache only to recover the already accessed PDF.
5. Download every attachment listed by the article page: Supplementary PDF, figures, tables, source data, protocol files, videos, zip archives, and other supporting files. Do not skip pure tables or data unless the user explicitly asks.
6. Validate downloaded PDFs with `scripts/inspect_pdf.py`; confirm the main PDF has a parseable page count and first-page text matching the article. For attachment PDFs, record whether embedded images are detected.
7. Rename the main paper and attachments using the rules in `references/naming-style.md`.
8. Report the final saved paths, main PDF validation result, and attachment count. Mention when no attachments were found.

## Naming

Read `references/naming-style.md` before renaming files.

Default main-paper pattern:

```text
<year><journal-abbrev> <concise Chinese topic>.pdf
```

Examples:

```text
2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态.pdf
2025Nat Commun 衰老卒中单细胞脑血免疫图谱.pdf
2023Sci Immunol 硬脑膜静脉窦周围MHCII巨噬细胞.pdf
```

Default attachment pattern:

```text
SI-<main-paper-basename>-s001.pdf
SI-<main-paper-basename>-s002-figures.pdf
SI-<main-paper-basename>-s003-table.xlsx
SI-<main-paper-basename>-s004-data.zip
```

Use the publisher page order for `s001`, `s002`, etc. Add a short type suffix when the page label or file content clearly indicates one of: `figures`, `table`, `data`, `protocol`, `video`, `supplement`.

## Download Notes

- Keep filenames short enough for Windows path limits while preserving year, journal abbreviation, and key Chinese topic.
- Do not intentionally store downloaded papers, attachments, or helper outputs on C drive. Use the configured D-drive literature-downloads folder by default and report that location.
- If a file with the target name already exists, compare size and PDF metadata before overwriting. Prefer adding `-2` only when the files are genuinely different.
- For Wiley/Advanced Science, page metadata may expose PDF and XML links through Crossref even when direct scripted downloads are blocked.
- For ScienceDirect, Springer Nature, Wiley, Cell Press, and similar publishers, supporting information links may be in tabs, hidden panels, "Appendix A", "Supplementary material", or "Data availability" sections.
- If attachments are bundled in one PDF or ZIP, save the bundle and name it according to the attachment pattern. Do not extract archives unless the user asks.

## Validation

Run:

```powershell
python <skill-dir>\scripts\inspect_pdf.py "<path-to-pdf>"
```

Expected output is JSON with `ok`, `page_count`, `first_page_text`, and `image_count`. Use `image_count > 0` to mark attachment PDFs as containing images.

If Python PDF libraries are missing, install nothing automatically unless the user asks. Fall back to checking `%PDF` header, `%%EOF` tail, file size, and first-page text extraction if another local PDF tool is available.
