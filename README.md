# Mostafa AI

Mostafa AI is an independent, experimental language-model project focused on Arabic and English text. It uses its own small decoder-only Transformer implementation and does not call an external AI API.

## Current status

The repository contains a tiny byte-level language-model prototype. It is a software starting point, not a trained assistant and not a ChatGPT-level model. The included sample text is only for pipeline smoke tests; it is far too small to teach useful language ability. No trained checkpoint is included yet.

## Project structure

- `zoka/model.py`: causal decoder-only Transformer implementation (internal package name retained for compatibility).
- `zoka/tokenizer.py`: UTF-8 byte tokenizer (256 token IDs).
- `train.py`: next-byte training with train/validation loss reporting.
- `chat.py`: terminal generation from a saved checkpoint.
- `scripts/check_dataset.py`: UTF-8, size, and duplicate-line checks before training.
- `tests/test_model.py`: tests for tokenization, model output, gradients, causal attention, and generation.
- `configs/tiny.json`: small prototype model settings.
- `data/train.txt`: tiny demonstration text only.

## Run

Install PyTorch:

```bash
pip install -r requirements.txt
```

Check the corpus first:

```bash
python scripts/check_dataset.py --data data/train.txt
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

Train after replacing the sample file with a substantially larger, clean, legally usable UTF-8 text corpus:

```bash
python train.py --data data/train.txt --steps 1000 --batch-size 16 --device auto
```

Chat with the resulting checkpoint:

```bash
python chat.py --checkpoint checkpoints/mostafa-ai-tiny.pt
```

The current sample dataset is intentionally too small for training and should fail the dataset size check. Do not use private customer data or copyrighted material without permission. Prefer text that is explicitly licensed for the intended use, and keep a record of each source and its license.

## Compute

The Android tablet can be used to manage this repository and inspect results. Meaningful training will likely require a cloud GPU; the tiny example is not a practical route to a capable assistant by itself. The training script automatically selects CUDA when available, or you can select `--device cpu` or `--device cuda`.

## Roadmap

1. Collect and document a properly licensed Arabic/English dataset.
2. Run dataset checks and automated tests.
3. Benchmark memory use and training speed on a cloud GPU.
4. Improve tokenizer, data pipeline, evaluation, and model size gradually.
5. Build a user-facing application only after the model has been trained and evaluated.

## Security and data

Never commit passwords, API keys, private customer records, or other confidential information. Avoid putting personal or sensitive information in training data.

## License

A license will be selected before distributing model weights or datasets.
