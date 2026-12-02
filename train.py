"""Train the tiny Mostafa AI language-model prototype."""
import argparse
import json
from pathlib import Path

import torch

from zoka.model import ZokaGPT
from zoka.tokenizer import ByteTokenizer


@torch.no_grad()
def estimate_loss(model, train_tokens, val_tokens, block_size, batch_size, device, batches=20):
    model.eval()
    results = {}
    for name, source in (("train", train_tokens), ("val", val_tokens)):
        losses = []
        for _ in range(batches):
            starts = torch.randint(0, len(source) - block_size - 1, (batch_size,))
            x = torch.stack([source[i:i + block_size] for i in starts]).to(device)
            y = torch.stack([source[i + 1:i + block_size + 1] for i in starts]).to(device)
            _, loss = model(x, y)
            losses.append(loss.item())
        results[name] = sum(losses) / len(losses)
    model.train()
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--config", default="configs/tiny.json")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--eval-every", type=int, default=100)
    parser.add_argument("--out", default="checkpoints/mostafa-ai-tiny.pt")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if args.steps < 1 or args.batch_size < 1 or args.eval_every < 1:
        raise ValueError("steps, batch-size, and eval-every must be positive")

    torch.manual_seed(args.seed)
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    tokenizer = ByteTokenizer()
    raw = Path(args.data).read_text(encoding="utf-8")
    tokens = torch.tensor(tokenizer.encode(raw), dtype=torch.long)
    block_size = int(config["block_size"])

    split = int(len(tokens) * 0.9)
    train_tokens, val_tokens = tokens[:split], tokens[split:]
    if len(train_tokens) <= block_size + 1 or len(val_tokens) <= block_size + 1:
        raise ValueError(
            f"Not enough text for block_size={block_size}. "
            "Add substantially more licensed training text before training."
        )

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Mostafa AI | device: {device} | tokens: {len(tokens)} | train: {len(train_tokens)} | val: {len(val_tokens)}")
    model = ZokaGPT(config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)

    for step in range(1, args.steps + 1):
        starts = torch.randint(0, len(train_tokens) - block_size - 1, (args.batch_size,))
        x = torch.stack([train_tokens[i:i + block_size] for i in starts]).to(device)
        y = torch.stack([train_tokens[i + 1:i + block_size + 1] for i in starts]).to(device)

        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        if step == 1 or step % args.eval_every == 0 or step == args.steps:
            metrics = estimate_loss(
                model, train_tokens, val_tokens, block_size, args.batch_size, device
            )
            print(
                f"step {step}/{args.steps} | "
                f"train loss {metrics['train']:.4f} | val loss {metrics['val']:.4f}"
            )

    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {"model": model.state_dict(), "config": config, "seed": args.seed},
        output,
    )
    print(f"Saved checkpoint: {output}")


if __name__ == "__main__":
    main()
