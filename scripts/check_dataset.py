"""Check a UTF-8 text corpus before attempting Mostafa AI training."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--config", default="configs/tiny.json")
    args = parser.parse_args()

    data_path = Path(args.data)
    config_path = Path(args.config)
    if not data_path.is_file():
        parser.error(f"data file not found: {data_path}")
    if not config_path.is_file():
        parser.error(f"config file not found: {config_path}")

    raw_bytes = data_path.read_bytes()
    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        parser.error(f"data is not valid UTF-8: {exc}")

    config = json.loads(config_path.read_text(encoding="utf-8"))
    block_size = int(config["block_size"])
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    unique_lines = set(lines)
    byte_count = len(raw_bytes)
    split = int(byte_count * 0.9)
    train_bytes, validation_bytes = split, byte_count - split

    print("Mostafa AI — dataset report")
    print(f"File: {data_path}")
    print(f"UTF-8 bytes/tokens: {byte_count}")
    print(f"Non-empty lines: {len(lines)}")
    print(f"Unique non-empty lines: {len(unique_lines)}")
    print(f"Exact duplicate lines: {len(lines) - len(unique_lines)}")
    print(f"Train/validation bytes (90/10): {train_bytes}/{validation_bytes}")
    print(f"Required minimum per split: more than {block_size} bytes")

    ready = train_bytes > block_size and validation_bytes > block_size
    if not ready:
        print("RESULT: NOT READY — add substantially more clean, licensed text.")
        raise SystemExit(2)
    if len(unique_lines) < len(lines):
        print("WARNING: duplicate lines exist; review the corpus for repetition.")
    print("RESULT: SIZE CHECK PASSED. This does not verify quality, rights, or factual accuracy.")


if __name__ == "__main__":
    main()
