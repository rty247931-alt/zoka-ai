# Mostafa AI seed dataset

This directory contains an original starter set authored for the Mostafa AI project. It is intended to test the data pipeline and establish a quality-review workflow; it is **not large enough to train a capable assistant**.

- `train.jsonl`: 100 original draft instruction/response records.
- `validation.jsonl`: 8 held-out examples. Do not train on these.
- Languages: Arabic and English.
- Coverage: basic and applied science, mathematics, programming, databases, web development, digital literacy, language learning, research skills, statistics, environment, and general reasoning.
- Conversation styles: single-turn explanations and translations, multi-step problem solving, debugging guidance, and multi-turn follow-up conversations.
- Format: one JSON object per line, with a `messages` array.

## Provenance and use

The examples were newly composed for this repository with AI assistance. They were not copied from a third-party dataset. Treat them as draft material requiring human factual and language review before any serious training run. No third-party dataset licence is being claimed for this authored seed.

## Limitations

The examples remain a small starter corpus, not a capable general-purpose training set. They do not provide sufficient scale, dialect coverage, expert verification, or multimodal examples for broad deployment. Some answers are intentionally concise and should be reviewed for correctness, clarity, and coverage. Expand the dataset using sources whose terms explicitly permit the intended training and distribution, retain a source/licence manifest for every source, deduplicate, and maintain a separate evaluation set.

## Validation

```bash
python scripts/check_instruction_dataset.py --data data/seed/train.jsonl --min-records 90
python scripts/check_instruction_dataset.py --data data/seed/validation.jsonl --min-records 5
```

Never train on `validation.jsonl`. Keep it held out for evaluation.
