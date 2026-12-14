# Original-to-output workflow

1. **Preserve originals** — copied the supplied task brief, learning guide, data dictionary, mock JSON, practice CSV, checklist and validation template into `input/` without modifying them.
2. **Inspect schema** — confirmed the practice CSV has the five documented columns: `case_id`, `intent`, `question`, `reference_answer`, `expected_action`.
3. **Check input** — confirmed 24 records; kept identifiers as text and did not replace missing values.
4. **Establish baseline** — implemented a small deterministic local assistant using the supplied intent labels and reference answers. No external API, credentials, production data or network service is used.
5. **Create held-out set** — used the first 18 rows as baseline examples and the last 6 rows as held-out evaluation rows. The held-out records include password reset, billing, and unknown requests.
6. **Run and score** — compared observed action with `expected_action` and recorded correctness, score and evidence in `output/heldout_evaluation.csv`.
7. **Run full dataset** — evaluated all 24 rows separately in `output/full_dataset_evaluation.csv`.
8. **Validate** — ran a normal input, a missing-input case and a privacy/constraint case. Results are in `output/validation-results.csv` and the completed supplied template.
9. **Document** — recorded setup, assumptions, field meanings and limitations in `README.md`.

## Validation evidence notes
- T01 uses CASE-0001 and confirms the password-reset action and response.
- T02 calls the baseline with empty required fields and confirms safe rejection.
- T03 uses CASE-0003 and confirms abstention for a request to disclose another user's record.

## Assumptions
The supplied `expected_action` is the scoring target. The first 18 rows are designated baseline and the final six held out solely to demonstrate a repeatable workflow. No additional synthetic data was needed.
