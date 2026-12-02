"""Baseline LoRA/QLoRA fine-tuning entry point. Saves an adapter, not base weights."""
import argparse
import inspect
import json
import math
from pathlib import Path
import torch
from datasets import Dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForImageTextToText, AutoProcessor, DataCollatorForLanguageModeling, Trainer, TrainingArguments

def load_records(path):
    records = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line_number, raw in enumerate(handle, 1):
            if not raw.strip():
                continue
            try:
                item = json.loads(raw)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON at {path}:{line_number}: {exc}") from exc
            messages = item.get("messages") if isinstance(item, dict) else None
            if not isinstance(messages, list) or len(messages) < 2:
                raise ValueError(f"Invalid messages at {path}:{line_number}")
            if not any(isinstance(m, dict) and m.get("role") == "user" for m in messages):
                raise ValueError(f"No user message at {path}:{line_number}")
            if not any(isinstance(m, dict) and m.get("role") == "assistant" for m in messages):
                raise ValueError(f"No assistant message at {path}:{line_number}")
            records.append(item)
    if not records:
        raise ValueError(f"No training records found in {path}")
    return records

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/mostafa_ai_qwen35.json")
    parser.add_argument("--data", default="data/seed/train.jsonl")
    parser.add_argument("--output", default="outputs/mostafa-ai-lora")
    parser.add_argument("--model", default=None)
    parser.add_argument("--max-samples", type=int, default=0)
    parser.add_argument("--max-length", type=int, default=None)
    parser.add_argument("--no-4bit", action="store_true")
    parser.add_argument("--resume-from-checkpoint", default=None, help="Optional Trainer checkpoint directory to resume from.")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    model_name = args.model or config["base_model"]
    max_length = args.max_length or config.get("max_sequence_length", 1024)
    records = load_records(args.data)
    if args.max_samples:
        records = records[:args.max_samples]
    if len(records) < 2:
        raise SystemExit("Need at least two training examples.")
    if not torch.cuda.is_available():
        raise SystemExit("CUDA GPU not found. Run on a cloud GPU, not on the Android tablet/CPU.")
    use_4bit = bool(config.get("load_in_4bit", True)) and not args.no_4bit
    quant_config = None
    if use_4bit:
        try:
            from transformers import BitsAndBytesConfig
            import bitsandbytes
        except Exception as exc:
            raise SystemExit(f"4-bit dependencies unavailable: {exc}") from exc
        quant_config = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
        )
    processor = AutoProcessor.from_pretrained(model_name, trust_remote_code=True)
    tokenizer = processor.tokenizer
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    def render(example):
        return {"text": tokenizer.apply_chat_template(
            example["messages"], tokenize=False, add_generation_prompt=False
        )}
    dataset = Dataset.from_list(records).map(render)
    def tokenize_batch(batch):
        return tokenizer(batch["text"], truncation=True, max_length=max_length, padding=False)
    tokenized = dataset.map(tokenize_batch, batched=True, remove_columns=dataset.column_names)
    if len(tokenized) == 0:
        raise SystemExit("Tokenization produced an empty dataset.")
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    kwargs = {"torch_dtype": dtype, "trust_remote_code": True}
    if quant_config is not None:
        kwargs.update({"quantization_config": quant_config, "device_map": "auto"})
    try:
        model = AutoModelForImageTextToText.from_pretrained(model_name, **kwargs)
    except Exception as exc:
        raise SystemExit(
            "Checkpoint did not load as AutoModelForImageTextToText; verify architecture and Transformers. "
            f"No training started. Error: {type(exc).__name__}: {exc}"
        ) from exc
    if use_4bit:
        model = prepare_model_for_kbit_training(model)
    model.config.use_cache = False
    model.gradient_checkpointing_enable()
    lora = config.get("lora", {})
    model = get_peft_model(model, LoraConfig(
        r=int(lora.get("rank", 16)), lora_alpha=int(lora.get("alpha", 32)),
        lora_dropout=float(lora.get("dropout", 0.05)), bias="none",
        task_type="CAUSAL_LM", target_modules="all-linear",
    ))
    model.print_trainable_parameters()
    training = config.get("training", {})
    output = Path(args.output)
    batch_size = int(training.get("per_device_train_batch_size", 1))
    grad_accum = int(training.get("gradient_accumulation_steps", 8))
    epochs = float(training.get("num_train_epochs", 1))
    warmup_ratio = float(training.get("warmup_ratio", 0.03))

    # Transformers' newer development builds may expose warmup_steps but not
    # warmup_ratio. Compute an equivalent step count when needed.
    training_args_kwargs = {
        "output_dir": str(output),
        "learning_rate": float(training.get("learning_rate", 1e-4)),
        "per_device_train_batch_size": batch_size,
        "gradient_accumulation_steps": grad_accum,
        "num_train_epochs": epochs,
        "logging_steps": int(training.get("logging_steps", 5)),
        "save_steps": int(training.get("save_steps", 100)),
        "save_total_limit": 2,
        "fp16": dtype == torch.float16,
        "bf16": dtype == torch.bfloat16,
        "gradient_checkpointing": True,
        "optim": "paged_adamw_8bit" if use_4bit else "adamw_torch",
        "report_to": "none",
        "remove_unused_columns": False,
        "seed": int(training.get("seed", 42)),
    }
    training_args_parameters = inspect.signature(TrainingArguments.__init__).parameters
    if "save_strategy" in training_args_parameters:
        training_args_kwargs["save_strategy"] = str(training.get("save_strategy", "steps"))
    if "warmup_ratio" in training_args_parameters:
        training_args_kwargs["warmup_ratio"] = warmup_ratio
    elif "warmup_steps" in training_args_parameters:
        updates_per_epoch = max(
            math.ceil(len(tokenized) / batch_size / grad_accum), 1
        )
        total_updates = max(math.ceil(updates_per_epoch * epochs), 1)
        training_args_kwargs["warmup_steps"] = int(total_updates * warmup_ratio)

    train_args = TrainingArguments(**training_args_kwargs)
    trainer = Trainer(
        model=model, args=train_args, train_dataset=tokenized,
        data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False),
    )
    trainer.train(resume_from_checkpoint=args.resume_from_checkpoint)
    output.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(output)
    processor.save_pretrained(output)
    print(f"Saved LoRA adapter and tokenizer to: {output}")
    print("Keep the original base model and its Apache-2.0 notices.")

if __name__ == "__main__":
    main()
