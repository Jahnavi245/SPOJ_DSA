# Data Model

The generated catalog is designed for a static dashboard, so each question record is self-contained and client-side friendly.

## Canonical question fields

- `question_id`: dashboard-local identifier.
- `question_name`: display title selected from the preferred source row.
- `question_code`: normalized SPOJ code in uppercase.
- `difficulty`: `Easy`, `Medium`, or `Hard`.
- `topic`: broad category inferred from source text and tags.
- `subtopic`: source topic name or the first meaningful tag/prerequisite.
- `problem_statement_url`: outbound link to SPOJ.
- `tags`: array of source tags.
- `recommended_prerequisites`: merged prerequisite arrays from the source JSON.
- `description`: best available description text from the source collection.
- `popularity_score`: duplicate-frequency proxy derived from the raw source rows.
- `source_file`: source JSON file that supplied the canonical record.

## Intentionally sparse fields

These fields exist because the dashboard format expects them, but the current source collection does not populate them consistently:

- `time_limit`
- `memory_limit`
- `acceptance_rate`
- `companies_asked`
- `solution_availability`
- `editorial_availability`

They stay empty or `false` until real source data is available.

## Related question strategy

The dataset leaves `similar_problems` and `recommended_next_questions` empty during generation to keep the build fast on the full corpus. The UI computes those lists on demand from the loaded dataset when a detail page is opened.