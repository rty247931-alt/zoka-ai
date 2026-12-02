"""Run a prompt against the base checkpoint and a saved Mostafa AI LoRA adapter."""
import argparse
import torch
from peft import PeftModel
from transformers import AutoModelForImageTextToText, AutoProcessor

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-model", default="Qwen/Qwen3.5-4B-Base")
    parser.add_argument("--adapter", default="outputs/mostafa-ai-lora")
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--max-new-tokens", type=int, default=256)
    args = parser.parse_args()
    if not torch.cuda.is_available():
        raise SystemExit("CUDA GPU not found. This example expects a GPU inference environment.")
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    processor = AutoProcessor.from_pretrained(args.base_model, trust_remote_code=True)
    model = AutoModelForImageTextToText.from_pretrained(
        args.base_model, torch_dtype=dtype, device_map="auto", trust_remote_code=True
    )
    model = PeftModel.from_pretrained(model, args.adapter)
    inputs = processor.apply_chat_template(
        [{"role": "user", "content": args.prompt}],
        add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",
    ).to(model.device)
    input_length = inputs.input_ids.shape[-1]
    with torch.inference_mode():
        result = model.generate(
            **inputs, max_new_tokens=args.max_new_tokens, do_sample=True,
            temperature=0.7, top_p=0.9, pad_token_id=processor.tokenizer.eos_token_id,
        )
    print(processor.decode(result[0][input_length:], skip_special_tokens=True))

if __name__ == "__main__":
    main()
