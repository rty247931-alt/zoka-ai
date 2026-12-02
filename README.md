# ZOKA AI

ZOKA AI is an independent, experimental language-model project focused on Arabic and English text.

## Project status

This repository is the starting point for a small model prototype. It is not a ChatGPT-level system. The first milestone is a compact decoder-only Transformer that can be trained with PyTorch on a cloud GPU or a suitable computer.

## Planned milestones

1. Build a byte-level tokenizer for UTF-8 text.
2. Implement a small causal Transformer language model.
3. Add a next-token training script and checkpoint saving.
4. Add a command-line chat script for trained checkpoints.
5. Prepare a carefully sourced, licensed Arabic/English training dataset.

## Development notes

- The Android tablet can be used to manage the repository and run lightweight tests, but meaningful model training will likely require a cloud GPU.
- Do not commit passwords, API keys, private customer records, or other confidential data.
- Tiny sample texts used in early tests are only for checking the training pipeline; they are not a capable general-purpose dataset.
- Model quality depends on architecture, data quality, compute, evaluation, and repeated training.

## License

A license will be selected before distributing model weights or datasets.
