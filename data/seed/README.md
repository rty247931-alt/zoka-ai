# Mostafa AI seed dataset

This directory contains an original starter set authored for the Mostafa AI project. It is intended to test the data pipeline and establish a quality-review workflow; it is **not large enough to train a capable general-purpose assistant**.

- `train.jsonl`: 300 draft instruction/response records (100 initial + 200 added in version 0.4.0).
- `validation.jsonl`: 8 held-out examples. Do not train on these.
- Languages: Arabic and English.
- Coverage: mathematics, science, programming, digital literacy, English vocabulary, research methods, statistics, geography, environment, reasoning, and practical communication.
- Format: one JSON object per line, with a `messages` array.

## Provenance and use

The examples were newly composed for this repository with AI assistance. They were not copied from a third-party dataset. The 200 added examples are draft material and require human factual and language review before any serious training run. No third-party dataset licence is being claimed for this authored seed.

## Limitations

This remains a small starter corpus, not a capable general-purpose training set. It does not provide sufficient scale, expert verification, broad dialect coverage, or multimodal examples for broad deployment. Expand using sources whose terms explicitly permit the intended training and distribution, retain a source/licence manifest for every source, deduplicate, and maintain a separate evaluation set.

## Validation

```bash
python scripts/check_instruction_dataset.py --data data/seed/train.jsonl --min-records 300
python scripts/check_instruction_dataset.py --data data/seed/validation.jsonl --min-records 5
```

Never train on `validation.jsonl`. Keep it held out for evaluation.
