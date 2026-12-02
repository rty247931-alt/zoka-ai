# Mostafa AI: training and release checklist

## Honest project status

The repository has a small AI-authored seed set (40 training records and 8 held-out validation records), data validation, a model configuration, and a baseline LoRA training entry point. This is enough to test the software path, not enough to create a strong general-purpose assistant. No Mostafa AI adapter weights have been trained yet.

## Before a real training run

1. Review every seed answer for factual and language quality.
2. Expand the dataset with diverse, appropriately licensed data. Record source URL, licence, permitted uses, acquisition date, and preprocessing notes for every source.
3. Keep validation/test records separate from training data. Never train on the held-out evaluation file.
4. Run the dataset validator and `python scripts/preflight_gpu.py` in the actual cloud-GPU environment.
5. Confirm the exact checkpoint loads with the installed Transformers version. Dependency imports alone do not prove architecture compatibility.
6. Run a short smoke test with `--max-samples 4 --max-length 512`; inspect loss, memory use, and generated outputs before scaling up.

## Commands

Install training requirements in a fresh Linux GPU environment:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-train.txt
python scripts/check_instruction_dataset.py --data data/seed/train.jsonl --min-records 2
python scripts/preflight_gpu.py
python scripts/train_lora.py --max-samples 4 --max-length 512 --output outputs/smoke-test
```

After a reviewed dataset and a successful smoke test:

```bash
python scripts/train_lora.py --data data/approved/train.jsonl --output outputs/mostafa-ai-lora
python scripts/generate.py --adapter outputs/mostafa-ai-lora --prompt 'اشرح لي مفهوم الطاقة'
```

The baseline training script applies causal-language-model loss to the rendered chat sequence, including prompt tokens. It is not a final optimized SFT recipe. A serious run should consider assistant-only loss masking and architecture-specific chat-template checks after the checkpoint loader has been verified.

## Evaluation gate

Do not call the model ready based only on falling training loss. Build a fixed held-out test set covering Arabic dialects and Modern Standard Arabic, English, factual QA, math, coding, instruction following, uncertainty, and safe refusals. Review outputs manually and record the exact base model revision and licence notices, dataset version and provenance, training config/seed/hardware/duration/final loss, evaluation results, known failure modes, adapter checksum, and reproducible inference command.

## Release gate

Release only after the smoke test completes, the adapter saves and reloads, held-out evaluation is reviewed, the model card documents the base model and data sources/licences, no secrets/private data are included, and deployment is tested on the intended GPU host.

The Android tablet is a control/review device, not the training host for this 4B model. Cloud GPU availability and cost must be confirmed before a full run. Base model weights remain subject to their original licence and attribution requirements.

The selected Qwen3.5-4B-Base checkpoint is a vision-language foundation model. The current dataset is text-only; the scripts therefore use the Transformers image-text-to-text model/processor interfaces and pass text conversations only. The first GPU smoke test must verify this exact checkpoint/Transformers combination before any long run.
