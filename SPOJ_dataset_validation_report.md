# SPOJ Dataset Validation Report

Date: 2026-06-01

## Scope

This report audits the dataset currently present in this workspace before attempting any missing-only generation.

## Source Files Found

- JSON sources found: `SPOJ_DSA_Complete_Reference.json`, `SPOJ_DSA_Extended_Problems.json`, `SPOJ_DSA_More_Problems.json`, `SPOJ_DSA_Curriculum.json`, and `SPOJ_DSA_Part4_Problems.json` through `SPOJ_DSA_Part540_Problems.json`
- Markdown found: `SPOJ_DSA_Complete_Reference.md`
- CSV found: none

## Key Finding

Safe generation of `missing_spoj_problems.csv` is currently blocked.

The current workspace does not contain the uploaded CSV that the requested workflow refers to, and the JSON dataset in the workspace is not internally consistent enough to be used as a reliable source of truth for missing-only generation against the real SPOJ catalog.

## Schema Findings

The workspace does not contain a single existing CSV schema to follow exactly.

The JSON dataset also has multiple top-level structures:

1. `topics[] -> problems[]`
2. `new_topics[] -> problems[]`
3. `problems[]`

Common problem fields observed:

- `serial`
- `code`
- `title`
- `link`
- `independent_difficulty`
- `description`
- `prerequisite_data_structures`
- `prerequisite_algorithms_concepts`
- `learning_requirements`
- `tags`
- `difficulty_reasoning`

Additional inconsistency:

- `SPOJ_DSA_Complete_Reference.json` also uses `spoj_difficulty`
- The requested fields such as `problem_slug`, `sample_input`, `sample_output`, `constraints`, `subtopic`, and CSV column ordering are not present as a stable schema in the workspace dataset

## Record Counts

- Total JSON problem records found: 24,303
- Unique problem codes found: 19,989
- Duplicate code groups found: 2,417
- Duplicate code instances found: 6,731

## Part File Counts

- Part files counted: 537
- First part file: `Part4`
- Last part file: `Part540`
- Total problem entries across part files: 24,153

Note:

- `24305` in `SPOJ_DSA_Part540_Problems.json` is the last serial number, not the count of unique problems.

## Duplicate Integrity Issues

Examples of repeated real SPOJ codes with multiple conflicting records:

- `AIBOHP` appears 8 times
- `ARRAYSUB` appears 3 times
- Top repeated codes include `PALIN`, `DQUERY`, `PRIME1`, `KQUERY`, `NHAY`, `ARITH`, `EDIST`, `HORRIBLE`, `INVCNT`, `TOPOSORT`

Examples of conflicting reuse:

1. `ARRAYSUB`
   - In `SPOJ_DSA_Complete_Reference.json`, it refers to the real SPOJ sliding-window maximum problem.
   - In `SPOJ_DSA_Part112_Problems.json`, it is reused as `ARRAYSUB Array Subscript Sort`, which is not the same problem.

2. `AIBOHP`
   - Appears in the reference and multiple later part files with different titles and varying difficulty labels.

This means duplicate detection by problem code already fails inside the current dataset.

## Catalog Authenticity Issues

Some late-part records appear synthetic rather than verifiable SPOJ problems.

Examples from `SPOJ_DSA_Part540_Problems.json`:

- `BIGOTED86`
- `DOMINEERING86`

These follow an internally generated naming pattern rather than a stable, known SPOJ code convention, and they point to SPOJ URLs that could not be verified from this environment.

Pattern counts found:

- Codes ending with `85`: 97
- Codes ending with `86`: 58

These patterns are not, by themselves, proof of invalidity, but in combination with the duplicate and semantic-conflict issues above, they make the dataset unsafe to extend automatically.

## External Catalog Verification

Attempts to obtain a reliable public machine-readable SPOJ catalog were unsuccessful.

Observed blockers:

- Official SPOJ pages return HTTP 403 to automated fetches from this environment.
- No public complete machine-readable catalog was identified during this audit.
- Because of that, a trustworthy full comparison against the live SPOJ catalog could not be completed automatically.

## Requested Validation Metrics

- Existing Dataset Records: 24,303
- Total SPOJ Problems Found: not reliably obtainable from this environment
- Missing Problems Identified: not safely derivable
- Missing Problems Generated: 0
- Duplicate Problems Skipped: generation not started because source integrity failed
- Invalid Records Skipped: generation not started because source integrity failed
- Final Records Generated: 0
- Coverage Percentage: not safely computable

## Conclusion

`missing_spoj_problems.csv` was not generated during this audit because doing so would risk introducing incorrect rows, duplicates, and schema drift.

## What Is Required To Safely Proceed

One of the following is needed:

1. The actual source CSV that should define the exact output schema.
2. An authoritative SPOJ catalog export or problem-code list to compare against.
3. A decision that the local JSON files, after deduplication and cleanup, should be treated as the only source of truth.

Without one of those, missing-only generation cannot be performed safely.