# Overview

This repository packages a SPOJ DSA study collection as a static dashboard and a normalized data bundle.

## What is included

- `index.html`: searchable dashboard with analytics and pagination.
- `question.html`: deep-linkable detail page for one question.
- `data/questions.json`: primary machine-readable dataset.
- `data/questions.csv`: spreadsheet-friendly export of the same normalized questions.
- `data/categories.json`: broad topic categories with subtopic counts.
- `data/topics.json`: topic counts for the dashboard analytics panel.
- `data/companies.json`: currently empty because the source collection does not contain reliable company attribution.

## Why the dataset is normalized

The raw workspace contains several shapes of JSON with overlapping and conflicting problem entries. The generated dataset deduplicates by problem code and selects a canonical record using source priority plus metadata richness.

## Regeneration

Rebuild the dataset whenever the source JSON files change:

```powershell
node .\build_dataset.mjs
```