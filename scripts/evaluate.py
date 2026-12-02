"""Generate side-by-side predictions for a held-out JSONL conversation set."""
import argparse
import json
from pathlib import Path
import torch
from peft import PeftModel
from transformers import AutoModelForImageTextToText, AutoProcessor


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/seed/validation.jsonl")
    parser.add_argument("--base-model", default="Qwen/Qwen3.5-4B-Base")
    parser.add_argument("--adapter", default="outputs/mostafa-ai-lora")
    parser.add_argument("--output", default="outputs/evaluation_predictions.jsonl")
    parser.add_argument("--max-new-tokens", type=int, default=256)
    args = parser.parse_args()
    if not torch.cuda.is_available():
        raise SystemExit("CUDA GPU not found. Run evaluation in a GPU environment.")
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    processor = AutoProcessor.from_pretrained(args.base_model, trust_remote_code=True)
    model = AutoModelForImageTextToText.from_pretrained(
        args.base_model, torch_dtype=dtype, device_map="auto", trust_remote_code=True
    )
    model = PeftModel.from_pretrained(model, args.adapter)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with Path(args.data).open("r", encoding="utf-8") as source, output_path.open("w", encoding="utf-8") as target:
        for line_number, raw in enumerate(source, 1):
            if not raw.strip():
                continue
            record = json.loads(raw)
            messages = record["messages"]
            if messages[-1]["role"] != "assistant":
                raise ValueError(f"Expected final assistant reference at line {line_number}")
            prompt = messages[:-1]
            inputs = processor.apply_chat_template(
                prompt, add_generation_prompt=True, tokenize=True,
                return_dict=True, return_tensors="pt"
            ).to(model.device)
            input_length = inputs.input_ids.shape[-1]
            with torch.inference_mode():
                generated = model.generate(
                    **inputs, max_new_tokens=args.max_new_tokens, do_sample=False,
                    pad_token_id=processor.tokenizer.eos_token_id,
                )
            prediction = processor.decode(generated[0][input_length:], skip_special_tokens=True)
            target.write(json.dumps({
                "reference": messages[-1]["content"],
                "prediction": prediction,
                "prompt_messages": prompt,
            }, ensure_ascii=False) + "\n")
            count += 1
    print(f"Wrote {count} held-out predictions to {output_path}")
    print("Review predictions manually; this script does not calculate a quality score.")


if __name__ == "__main__":
    main()
