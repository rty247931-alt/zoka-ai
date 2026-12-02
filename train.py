"""Train the tiny ZOKA language-model prototype."""
import argparse
import json
from pathlib import Path

import torch

from zoka.model import ZokaGPT
from zoka.tokenizer import ByteTokenizer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--config", default="configs/tiny.json")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--out", default="checkpoints/zoka-tiny.pt")
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    tokenizer = ByteTokenizer()
    raw = Path(args.data).read_text(encoding="utf-8")
    tokens = torch.tensor(tokenizer.encode(raw), dtype=torch.long)
    block_size = int(config["block_size"])
    if len(tokens) <= block_size + 1:
        raise ValueError("Training text is too short; add more licensed text to data/train.txt")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = ZokaGPT(config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)

    for step in range(1, args.steps + 1):
        starts = torch.randint(0, len(tokens) - block_size - 1, (args.batch_size,))
        x = torch.stack([tokens[i:i + block_size] for i in starts]).to(device)
        y = torch.stack([tokens[i + 1:i + block_size + 1] for i in starts]).to(device)
        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        if step == 1 or step % 100 == 0:
            print(f"step {step}/{args.steps} | loss {loss.item():.4f}")

    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    torch.save({"model": model.state_dict(), "config": config}, output)
    print(f"Saved checkpoint: {output}")


if __name__ == "__main__":
    main()
