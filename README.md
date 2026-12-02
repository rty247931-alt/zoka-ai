# Mostafa AI

Mostafa AI is an independent, experimental language-model project focused on Arabic and English text. It uses its own small decoder-only Transformer implementation and does not call an external AI API.

## Current status

The repository contains a tiny byte-level language-model prototype. It is a software starting point, not a trained assistant and not a ChatGPT-level model. The included sample text is only for pipeline smoke tests; it is far too small to teach useful language ability.

## Project structure

- `zoka/model.py`: causal decoder-only Transformer implementation (internal package name retained for compatibility).
- `zoka/tokenizer.py`: UTF-8 byte tokenizer (256 token IDs).
- `train.py`: next-byte training with train/validation loss reporting.
- `chat.py`: terminal generation from a saved checkpoint.
- `configs/tiny.json`: small prototype model settings.
- `data/train.txt`: tiny demonstration text only.

## Run

Install PyTorch:

```bash
pip install -r requirements.txt
```

Train the prototype:

```bash
python train.py --steps 1000 --batch-size 16
```

Chat with the resulting checkpoint:

```bash
python chat.py
```

The current sample dataset is too small for meaningful training and may fail the configured train/validation length check. Add a much larger, clean, legally usable text corpus before training. Do not use private customer data or copyrighted material without permission.

## Compute

The Android tablet can be used to manage this repository and inspect results. Meaningful training will likely require a cloud GPU; the tiny example is not a practical route to a capable assistant by itself.

## Roadmap

1. Expand and document a properly licensed Arabic/English dataset.
2. Add automated unit tests and a repeatable smoke test.
3. Benchmark memory use and training speed on a cloud GPU.
4. Improve tokenizer, data pipeline, evaluation, and model size gradually.
5. Build a user-facing application only after the model has been trained and evaluated.

## Security and data

Never commit passwords, API keys, private customer records, or other confidential information.

## License

A license will be selected before distributing model weights or datasets.
