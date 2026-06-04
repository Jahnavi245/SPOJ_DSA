# SPOJ DSA Dashboard

Static SPOJ problem browser and dataset downloads.

- Dashboard: `index.html`
- Master CSV: `spoj_dsa_master_questions.csv`
- Master Excel: `spoj_dsa_master_questions.xlsx`
- Source JSON bundle: `data/questions.json`

This repository turns a large local SPOJ interview-preparation collection into a static, GitHub Pages-compatible dashboard. It ships a normalized dataset, a searchable browser, a dedicated question detail page, and lightweight repo docs without requiring a backend or build framework.

## 🛠️ Tech Stack Used

- Data Pipeline: Python (`pandas`, `requests`) - collects, cleans, enriches, and exports data.
- Dashboard: HTML, CSS, JavaScript with Chart.js for analytics.
- Hosting: GitHub Pages (free, always online).

## Repository structure

```text
.
|-- README.md
|-- index.html
|-- question.html
|-- build_dataset.mjs
|-- package.json
|-- spoj_dsa_master_questions.csv
|-- spoj_dsa_master_questions.xlsx
|-- data/
|   |-- questions.json
|   |-- questions.csv
|   |-- categories.json
|   |-- topics.json
|   `-- companies.json
|-- assets/
|   |-- css/styles.css
|   |-- js/app.js
|   |-- js/data-utils.js
|   |-- js/question.js
|   `-- images/logo.svg
`-- docs/
    |-- overview.md
    `-- data-model.md
```

## Features

- Search by SPOJ code, title, topic, subtopic, tags, and prerequisite keywords.
- Filter by difficulty, topic, and company metadata when present.
- Sort by popularity, name, code, difficulty, or topic.
- Browse with client-side pagination.
- Inspect analytics cards and top-topic distribution.
- Open a dedicated detail page for each question.
- Open a local question detail page directly by entering a problem code.
- Toggle light and dark themes.
- Regenerate the normalized dataset with one script.
- Download root-level CSV and Excel exports directly from GitHub Pages.

## Data model

The dashboard normalizes mixed JSON sources into a single deduplicated catalog keyed by `question_code`.

- `question_id`: stable dashboard identifier.
- `question_name`: preferred display title from the richest source record.
- `question_code`: SPOJ problem code used for deduplication.
- `difficulty`: normalized to `Easy`, `Medium`, or `Hard`.
- `topic` and `subtopic`: inferred from source metadata and tags.
- `problem_statement_url`: original SPOJ problem URL.
- `tags`: source tags preserved as an array.
- `recommended_prerequisites`: merged prerequisite fields from source JSON.
- `similar_problems` and `recommended_next_questions`: left empty in generated data and computed on demand in the UI.
- `time_limit`, `memory_limit`, `acceptance_rate`, `companies_asked`: preserved as `null` or empty when absent from source files.
- `popularity_score`: derived from how often a code appears in the raw collection.

## Generate the dataset

Run the generator from the repository root:

```powershell
npm install
node .\build_dataset.mjs
```

Current generated output:

- `24,303` source rows processed.
- `19,989` unique question codes retained after deduplication.
- `22` broad topic buckets.
- Root-level CSV and Excel downloads emitted for public distribution.

## Serve locally

Any static file server works. For example:

```powershell
npx serve .
```

Then open the local URL and navigate to `index.html`.

## Run tests

Run the lightweight utility test suite from the repository root:

```powershell
npm test
```

## GitHub Pages

This repository is already static-site ready. You can publish from the repository root with GitHub Pages, or move the same files into a Pages publishing branch if you prefer.

Final dashboard link:

- https://jahnavi245.github.io/SPOJ_DSA/

## Notes

- The source collection contains duplicate and conflicting records, so the dashboard uses the earliest curated source and richer metadata when choosing a canonical row for a problem code.
- Some metadata requested by the dashboard format does not exist in the source JSON. Those fields remain intentionally empty instead of being fabricated.
- `missing_spoj_problems.csv` is preserved as a separate artifact from the earlier official sitemap comparison and is not merged into the normalized question catalog.