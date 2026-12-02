# Mostafa AI dataset package

- data/batch_00N.jsonl: hand-authored examples (messages format), with .meta.jsonl sidecars (topic, lang, tags, source).
- data/train_additions_clean.jsonl: all batches merged after QA (validation/duplicate checks).
- data/validation.jsonl: copy of the validation set used for the leakage check.
- tools/qa.py: structure, duplicate, leakage check and report; tools/build_batch_00N.py: sources of each batch.
- reports/report.md: latest QA report.

Run with your original train file:
python tools/qa.py --train data/train.jsonl data/batch_001.jsonl data/batch_002.jsonl data/batch_003.jsonl data/batch_004.jsonl --val data/validation.jsonl --out reports --merge data/train_clean.jsonl

Status: no training or evaluation has been run. Examples need human review (facts, dialect).
