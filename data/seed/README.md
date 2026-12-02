# Mostafa AI seed dataset

This directory contains an original starter set authored for the Mostafa AI project. It is intended to test the data pipeline and establish a quality-review workflow; it is **not large enough to train a capable assistant**.

- `train.jsonl`: 70 original draft instruction/response examples.
- `validation.jsonl`: 8 held-out examples. Do not train on these.
- Languages: Arabic (including some conversational phrasing) and English.
- Topics include basic science, mathematics, programming, digital literacy, language, and reasoning.
- Format: one JSON object per line, with a `messages` array.

## Provenance and use

The examples were newly composed for this repository with AI assistance. They were not copied from a third-party dataset. Treat them as draft material requiring human factual and language review before any serious training run. No third-party dataset licence is being claimed for this authored seed.

## Limitations

The examples are short and cover only a small range of topics. They do not provide sufficient scale, depth, dialect coverage, reasoning diversity, or expert verification for general-purpose instruction tuning. Expand the dataset using sources whose terms explicitly permit the intended training and distribution, retain a source/licence manifest for every source, deduplicate, and maintain a separate evaluation set.

Validate the files:

```bash
python scripts/check_instruction_dataset.py --data data/seed/train.jsonl --min-records 60
python scripts/check_instruction_dataset.py --data data/seed/validation.jsonl --min-records 5
```
