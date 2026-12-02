"""Chat with a trained Mostafa AI checkpoint from the terminal."""
import argparse
import torch

from zoka.model import ZokaGPT
from zoka.tokenizer import ByteTokenizer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint", default="checkpoints/mostafa-ai-tiny.pt")
    parser.add_argument("--max-new-tokens", type=int, default=160)
    parser.add_argument("--temperature", type=float, default=0.8)
    args = parser.parse_args()

    device = "cuda" if torch.cuda.is_available() else "cpu"
    saved = torch.load(args.checkpoint, map_location=device)
    model = ZokaGPT(saved["config"]).to(device)
    model.load_state_dict(saved["model"])
    model.eval()
    tokenizer = ByteTokenizer()

    print("Mostafa AI prototype — type /exit to quit.")
    while True:
        prompt = input("\nYou: ").strip()
        if prompt.lower() in {"/exit", "/quit"}:
            break
        if not prompt:
            continue
        ids = torch.tensor([tokenizer.encode(prompt)], dtype=torch.long, device=device)
        output = model.generate(ids, args.max_new_tokens, args.temperature)[0].tolist()
        print("Mostafa AI:", tokenizer.decode(output[len(ids[0]):]))


if __name__ == "__main__":
    main()
