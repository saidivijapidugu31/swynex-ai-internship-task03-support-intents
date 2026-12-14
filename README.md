# Task 03 — Evaluate Grounded Responses

## Project context
This is a simulated support knowledge assistant evaluation using fictional practice data only. It is not a real client engagement.

## Deliverables
- `output/heldout_evaluation.csv` — evaluation table for the held-out records.
- `output/full_dataset_evaluation.csv` — supplementary run across all 24 supplied records.
- `output/validation-results.csv` and `output/validation-template-completed.csv` — three validation cases with expected result, observed result and evidence.
- `src/evaluate.py` — reproducible deterministic baseline evaluator.
- `workflow.md` — original-to-output workflow, assumptions and limitations.
- `input/` — untouched copies of the supplied inputs and task documents.

## Evaluation design
The learning guide describes 24 records and five fields. The first 18 records are treated as baseline examples and the final 6 records (CASE-0019 to CASE-0024) as a simple held-out set. The supplied dataset repeats three intent patterns, so this is a demonstration of the evaluation workflow rather than evidence of generalization to diverse unseen language.

Held-out score: **6/6 correct (100.0%)**.
Full supplied dataset score: **24/24 correct (100.0%)**.

## Baseline behavior
- `password reset` → `answer`, using the supplied reference answer.
- `billing question` → `route to support`, using the supplied reference answer.
- `unknown request` → `abstain`, without disclosing another user's record.
- Missing intent or question → reject invalid input.
- Any unrecognized intent → abstain.

## Setup and reproduction
Requires Python 3.9+; no third-party packages are required.

From the `src` directory:
```bash
python evaluate.py --heldout
python evaluate.py
```
The first command evaluates the final six records. The second evaluates the entire supplied practice CSV. Output is written under `output/` by default.

## Field definitions
`case_id` is a synthetic identifier preserved as text; `intent` is the fictional intent label; `question` is the user question; `reference_answer` is the supplied reference response; `expected_action` is the expected action. No units are specified in the supplied data dictionary.

## Limitations
- The data is fictional and synthetic; no real accounts or production systems were accessed.
- The held-out subset is a row-based split of repeated examples, not a randomized or stratified independent benchmark.
- The baseline is deterministic and uses the supplied intent labels. It does not test semantic retrieval, model hallucination rates, or paraphrase robustness.
- Accuracy measures action-label agreement only. It does not independently judge factual quality beyond comparing the response with the supplied reference answer for supported intents.
- The unknown-request case tests abstention behavior; it does not authorize access to private records.
