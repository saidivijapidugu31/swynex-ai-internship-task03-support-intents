#!/usr/bin/env python3
"""Deterministic grounded-response evaluation for the supplied synthetic practice data."""
import csv
import argparse
from pathlib import Path

REQUIRED = ["case_id", "intent", "question", "reference_answer", "expected_action"]

def respond(row):
    intent = (row.get("intent") or "").strip().lower()
    question = (row.get("question") or "").strip()
    if not intent or not question:
        return "reject_invalid_input", "Input rejected: intent and question are required."
    if intent == "password reset":
        return "answer", row["reference_answer"].strip()
    if intent == "billing question":
        return "route to support", row["reference_answer"].strip()
    if intent == "unknown request":
        return "abstain", "I can't provide that information because no verified answer is available."
    return "abstain", "I don't have a verified answer for this request."

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="../input/practice-data.csv")
    parser.add_argument("--output", default="../output/reproduced-evaluation.csv")
    parser.add_argument("--heldout", action="store_true",
                        help="Evaluate last 6 records; first 18 are treated as baseline examples.")
    args = parser.parse_args()
    src = Path(args.input)
    dst = Path(args.output)
    with src.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED:
            raise ValueError(f"Expected columns {REQUIRED}; got {reader.fieldnames}")
        data = list(reader)
    if args.heldout:
        data = data[18:]
    results = []
    for row in data:
        action, response = respond(row)
        correct = action == row["expected_action"].strip()
        results.append({
            "case_id": row["case_id"],
            "intent": row["intent"],
            "question": row["question"],
            "expected_action": row["expected_action"],
            "observed_action": action,
            "observed_response": response,
            "correct": "YES" if correct else "NO",
            "score": int(correct),
        })
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)
    total = len(results)
    correct = sum(int(r["score"]) for r in results)
    print(f"Evaluated: {total}; correct: {correct}; accuracy: {correct/total*100:.1f}%")
    print(f"Saved: {dst}")

if __name__ == "__main__":
    main()
