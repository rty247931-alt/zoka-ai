"""Train the tiny Mostafa AI language-model prototype."""
import argparse
import json
from pathlib import Path

import torch

from zoka.model import ZokaGPT
from zoka.tokenizer import ByteTokenizer


@torch.no_grad()
def estimate_loss(model, train_tokens, val_tokens, block_size, batch_size, device, batches=20):
    was_training = model.training
    model.eval()
    results = {}
    for name, source in (("train", train_tokens), ("val", val_tokens)):
        losses = []
        # The upper bound is exclusive; len(source) - block_size is the
        # largest valid start because the target is shifted by one byte.
        high = len(source) - block_size
        for _ in range(batches):
            starts = torch.randint(0, high, (batch_size,))
            x = torch.stack([source[i:i + block_size] for i in starts]).to(device)
            y = torch.stack([source[i + 1:i + block_size + 1] for i in starts]).to(device)
            _, loss = model(x, y)
            losses.append(loss.item())
        results[name] = sum(losses) / len(losses)
    model.train(was_training)
    return results


def main():
    parser = argparse.ArgumentParser(description="Train Mostafa AI from a UTF-8 text corpus.")
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--config", default="configs/tiny.json")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--eval-every", type=int, default=100)
    parser.add_argument("--eval-batches", type=int, default=20)
    parser.add_argument("--out", default="checkpoints/mostafa-ai-tiny.pt")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    args = parser.parse_args()

    if min(args.steps, args.batch_size, args.eval_every, args.eval_batches) < 1:
        parser.error("steps, batch-size, eval-every, and eval-batches must be positive")
    if args.lr <= 0:
        parser.error("lr must be greater than zero")

    config_path = Path(args.config)
    data_path = Path(args.data)
    if not config_path.is_file():
        parser.error(f"config file not found: {config_path}")
    if not data_path.is_file():
        parser.error(f"training data file not found: {data_path}")

    config = json.loads(config_path.read_text(encoding="utf-8"))
    tokenizer = ByteTokenizer()
    if int(config.get("vocab_size", -1)) != tokenizer.vocab_size:
        parser.error(f"config vocab_size must be {tokenizer.vocab_size} for ByteTokenizer")
    block_size = int(config["block_size"])
    if block_size < 2:
        parser.error("config block_size must be at least 2")

    raw = data_path.read_text(encoding="utf-8")
    tokens = torch.tensor(tokenizer.encode(raw), dtype=torch.long)
    split = int(len(tokens) * 0.9)
    train_tokens, val_tokens = tokens[:split], tokens[split:]
    if len(train_tokens) <= block_size or len(val_tokens) <= block_size:
        parser.error(
            f"Not enough text for block_size={block_size}: got {len(train_tokens)} "
            f"training bytes and {len(val_tokens)} validation bytes. "
            "Add a larger, legally usable UTF-8 text corpus."
        )

    if args.device == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA was requested but is not available in this environment")
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    torch.manual_seed(args.seed)
    if device == "cuda":
        torch.cuda.manual_seed_all(args.seed)

    print(
        f"Mostafa AI | device: {device} | bytes: {len(tokens)} | "
        f"train: {len(train_tokens)} | validation: {len(val_tokens)}"
    )
    model = ZokaGPT(config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)

    for step in range(1, args.steps + 1):
        starts = torch.randint(0, len(train_tokens) - block_size, (args.batch_size,))
        x = torch.stack([train_tokens[i:i + block_size] for i in starts]).to(device)
        y = torch.stack([train_tokens[i + 1:i + block_size + 1] for i in starts]).to(device)

        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        if step == 1 or step % args.eval_every == 0 or step == args.steps:
            metrics = estimate_loss(
                model, train_tokens, val_tokens, block_size, args.batch_size,
                device, batches=args.eval_batches
            )
            print(
                f"step {step}/{args.steps} | "
                f"train loss {metrics['train']:.4f} | "
                f"validation loss {metrics['val']:.4f}"
            )

    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "format_version": 1,
            "model": model.state_dict(),
            "config": config,
            "seed": args.seed,
            "training_bytes": len(tokens),
        },
        output,
    )
    print(f"Saved checkpoint: {output}")


if __name__ == "__main__":
    main()
