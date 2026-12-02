# Mostafa AI seed dataset

This is an original starter corpus authored for the Mostafa AI project. It is intended to exercise the data pipeline and establish a quality-review workflow; it is **not large enough to train a capable general-purpose assistant**.

- `train.jsonl`: 708 draft instruction/response records (500 previous records + 208 reviewed Batch004 additions in version 0.6.0).
- `validation.jsonl`: 8 held-out examples. Do not train on these.
- Languages: Arabic (Egyptian and Modern Standard), English, Spanish, and French.
- `batch004.jsonl` and `batch004.meta.jsonl`: preserved Batch004 additions and line-aligned metadata.
- Programming topics added: Python, JavaScript, HTML, CSS, algorithms, data structures, and web development.
- Format: one JSON object per line, with a `messages` array.

## Provenance and review

The examples were newly composed for this repository with AI assistance and were not copied from a third-party dataset. The 200 programming examples are draft educational material and require review by an experienced developer. Code-related guidance should be tested against current language and framework versions before use. No third-party dataset licence is being claimed for this authored seed.

Batch004 passed structural checks, role sequencing checks, exact/near-duplicate checks, and an 8-record validation-leakage check. These automated checks do not prove factual correctness or code correctness. The package metadata describes the examples as original/authored; that claim has not been independently verified. Keep the whole corpus in draft status until human review and code testing are complete.

## Limitations

This remains a small starter corpus, not a capable general-purpose training set. It does not provide sufficient scale, expert verification, broad dialect coverage, or multimodal examples for broad deployment. Expand only with sources whose terms explicitly permit the intended training and distribution. Record source and licence information, deduplicate, test code examples, and keep a separate evaluation set.

## Validation

```bash
python scripts/check_instruction_dataset.py --data data/seed/train.jsonl --min-records 500
python scripts/check_instruction_dataset.py --data data/seed/validation.jsonl --min-records 5
```

Never train on `validation.jsonl`. Keep it held out for evaluation.
