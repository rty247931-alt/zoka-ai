# Mostafa AI

Mostafa AI is an independent model-customization project. The goal is to produce and own a customized set of model weights, with no external AI inference API.

## Current status

The repository began with a tiny byte-level Transformer prototype. That prototype is useful for software tests, but it is not a capable general-purpose assistant and is not the foundation selected for the next training stage.

The selected foundation candidate is **Qwen/Qwen3.5-4B-Base**:
- 4B language-model parameters.
- The model card reports support for 201 languages and dialects.
- The Hugging Face model card lists the Apache 2.0 license.
- The base checkpoint is intended for fine-tuning and supports LoRA-style adaptation.

Official model card: https://huggingface.co/Qwen/Qwen3.5-4B-Base

This is a foundation-model choice, not a claim that Mostafa AI has already been trained. The first technical milestone is a successful cloud-GPU load and a small fine-tuning smoke test. We will verify the exact Transformers/PEFT compatibility before running a full training job.

## Training approach

1. Start from the selected open-weight foundation checkpoint.
2. Prepare a documented, legally usable Arabic/English and multilingual instruction dataset.
3. Validate the JSONL dataset with `scripts/check_instruction_dataset.py`.
4. Run a small cloud-GPU compatibility and memory test.
5. Fine-tune with LoRA/QLoRA where supported, evaluate against a held-out test set, and save Mostafa AI adapter weights.
6. Keep the base model attribution and license with every distributed model package.

LoRA initially creates a separate adapter containing Mostafa AI's learned changes. It does not mean the original foundation weights were trained from scratch. The adapter can later be packaged with the base model for deployment; we will not claim ownership of the original Qwen base weights.

## Dataset format

Use one JSON object per line in `data/instructions.example.jsonl` (do not put private or sensitive information in training data):

```json
{"messages":[{"role":"user","content":"ما عاصمة مصر؟"},{"role":"assistant","content":"القاهرة."}]}
{"messages":[{"role":"user","content":"Translate hello into Arabic."},{"role":"assistant","content":"مرحبًا."}]}
```

These are format examples only, not a useful training corpus. Replace them with a larger, diverse, licensed dataset and keep a source/license record. Never use private customer records or copyrighted material without permission.

Check a dataset:

```bash
python scripts/check_instruction_dataset.py --data data/instructions.jsonl
```

## Environment

The Android tablet can be used to manage the repository and review training results. The 4B checkpoint and meaningful fine-tuning require a cloud GPU; the tablet is not the training machine.

Install the existing prototype dependencies:

```bash
pip install -r requirements.txt
```

The separate training environment dependencies are listed in `requirements-train.txt`. Qwen3.5 support requires a recent Transformers build; validate the model load before starting a long job.

## Existing prototype

The original tiny implementation remains in the repository for regression tests:
- `zoka/model.py`: tiny causal Transformer.
- `zoka/tokenizer.py`: UTF-8 byte tokenizer.
- `train.py` and `chat.py`: prototype-only training and terminal generation.
- `tests/test_model.py`: prototype unit tests.

These files do not train or run Qwen3.5. The new model path is being introduced separately to avoid breaking the existing tests.

## Security and licensing

- Do not commit passwords, API keys, private customer records, or other confidential information.
- Keep dataset source and license records.
- Preserve the foundation model's Apache 2.0 license and required notices when redistributing.
- No external AI inference API is part of the intended architecture.

## Project identity

Project name: **Mostafa AI**  
Repository: https://github.com/rty247931-alt/zoka-ai


## Training scripts added

- `scripts/preflight_gpu.py`: reports Python/dependency/CUDA/GPU information before training.
- `scripts/train_lora.py`: baseline LoRA/QLoRA fine-tuning entry point; saves a PEFT adapter.
- `scripts/generate.py`: GPU inference using the base checkpoint plus a saved adapter.
- `docs/TRAINING_AND_RELEASE.md`: smoke-test commands, data review, evaluation, and release gates.

Start with the smoke test, not a full run:

```bash
python scripts/preflight_gpu.py
python scripts/train_lora.py --max-samples 4 --max-length 512 --output outputs/smoke-test
```

These scripts are a baseline implementation. The selected checkpoint's exact architecture and chat template still need to be verified on the target GPU environment. No trained adapter is included in this repository yet.

The Qwen3.5 checkpoint is multimodal (vision-language), so the training and inference scripts use Transformers' image-text-to-text model and processor classes even though the current seed corpus is text-only. See the official [Qwen3.5 model documentation](https://huggingface.co/docs/transformers/model_doc/qwen3_5).
