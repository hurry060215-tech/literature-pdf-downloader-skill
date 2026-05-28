# Naming Style

## Main PDF

Use:

```text
<year><journal-abbrev> <concise Chinese topic>.pdf
```

Rules:

- Keep the publication year and journal abbreviation in every main PDF filename.
- Use journal abbreviations, not full journal names.
- Put a single space between `<year><journal-abbrev>` and the Chinese topic.
- Write the topic in concise Chinese, preserving the most useful retrieval cues: tissue/disease/model, key cell type, method, and key mechanism or conclusion.
- Do not use pure DOI, pure publisher ID, or long English title as the final filename unless the topic cannot be inferred.
- Remove Windows-illegal characters: `< > : " / \ | ? *`. Convert awkward punctuation to spaces or concise Chinese punctuation.
- Avoid trailing spaces and repeated spaces.

Examples:

```text
2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态.pdf
2025Nat Commun 衰老卒中单细胞脑血免疫图谱.pdf
2024Cell 人骨髓空间多组学图谱.pdf
2023Sci Immunol 硬脑膜静脉窦周围MHCII巨噬细胞.pdf
2022Immunology B细胞marker.pdf
```

## Journal Abbreviations

Abbreviation priority:

1. ISO/NLM abbreviation from article metadata.
2. Existing local directory convention.
3. Common manual abbreviation.

Known local conventions:

| Full journal | Filename abbreviation |
| --- | --- |
| Advanced Science | Adv Sci |
| Nature Communications | Nat Commun |
| Cell Reports | Cell Rep |
| Science Immunology | Sci Immunol |
| Journal of Cerebral Blood Flow & Metabolism | JCBFM |
| Journal of Neuroinflammation | JNI |
| Journal of Experimental Medicine | JEM |
| Proceedings of the National Academy of Sciences | PNAS |
| Nature | Nature |
| Cell | Cell |
| Immunology | Immunology |
| Nature Neuroscience | Nat Neurosci |
| Nature Aging | Nat Aging |
| Scientific Data | Sci Data |
| Brain, Behavior, and Immunity | BBI |
| Current Opinion in Immunology | Curr Opin Immunol |

When uncertain, use a recognizable standard abbreviation and keep it ASCII.

## Chinese Topic Guidance

Good topic phrases are short but searchable:

- Disease/model: `卒中`, `MCAO`, `pdMCAO`, `SAH`, `AD`, `PD`, `TBI`, `胶质母细胞瘤`
- Tissue/source: `颅骨骨髓`, `脑膜`, `硬脑膜`, `骨髓`, `CSF`, `外周血`, `脂肪`
- Method: `单细胞`, `空间转录组`, `空间多组学`, `图谱`, `流式`
- Cell/mechanism: `BAM`, `小胶质`, `巨噬细胞`, `LYVE1`, `MHCII`, `IFN`, `CAV-1`, `淋巴引流`

Prefer:

```text
2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态.pdf
```

Avoid:

```text
Adhesion-Related_Macrophages_Regulate_Metabolic_Homeostasis_Through_CAV-1_Dependency.pdf
10.1002-advs.202520936.pdf
ADVS-13-e20936.pdf
```

## Attachments

Attachments inherit the main PDF basename.

Pattern:

```text
SI-<main-paper-basename>-sNNN[-type].<ext>
```

Rules:

- Always use `SI-` prefix.
- Number attachments in article-page order: `s001`, `s002`, `s003`.
- Add a type suffix only when clear: `figures`, `table`, `data`, `protocol`, `video`, `supplement`.
- Preserve original extension when known.
- If the publisher provides only a generic label, use no type suffix for the first supplementary PDF, or `supplement` for additional generic files.

Examples:

```text
SI-2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态-s001.pdf
SI-2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态-s002-figures.pdf
SI-2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态-s003-table.xlsx
SI-2026Adv Sci 脂肪黏附相关巨噬细胞CAV-1调控代谢稳态-s004-data.zip
```
