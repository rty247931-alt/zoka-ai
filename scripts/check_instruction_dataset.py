"""Validate a JSONL instruction dataset for Mostafa AI."""
import argparse
import json
from pathlib import Path


ALLOWED_ROLES = {"system", "user", "assistant"}


def validate_record(record, line_number):
    if not isinstance(record, dict):
        raise ValueError(f"line {line_number}: each JSONL item must be an object")
    messages = record.get("messages")
    if not isinstance(messages, list) or len(messages) < 2:
        raise ValueError(f"line {line_number}: 'messages' must contain at least two messages")

    roles = []
    for index, message in enumerate(messages):
        if not isinstance(message, dict):
            raise ValueError(f"line {line_number}: message {index} must be an object")
        role = message.get("role")
        content = message.get("content")
        if role not in ALLOWED_ROLES:
            raise ValueError(f"line {line_number}: unsupported role {role!r}")
        if not isinstance(content, str) or not content.strip():
            raise ValueError(f"line {line_number}: message {index} needs non-empty string content")
        roles.append(role)

    if "user" not in roles or "assistant" not in roles:
        raise ValueError(f"line {line_number}: each record needs user and assistant messages")
    if roles[-1] != "assistant":
        raise ValueError(f"line {line_number}: final message must be from assistant")
    return sum(len(message["content"]) for message in messages)


def main():
    parser = argparse.ArgumentParser(description="Validate Mostafa AI instruction data in JSONL format.")
    parser.add_argument("--data", required=True, help="Path to UTF-8 JSONL dataset")
    parser.add_argument("--min-records", type=int, default=1)
    args = parser.parse_args()

    path = Path(args.data)
    if not path.is_file():
        parser.error(f"dataset file not found: {path}")
    if args.min_records < 1:
        parser.error("--min-records must be at least 1")

    count = 0
    total_chars = 0
    seen = set()
    duplicates = 0
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, 1):
            if not raw_line.strip():
                continue
            try:
                record = json.loads(raw_line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"Invalid JSON on line {line_number}: {exc}")
            total_chars += validate_record(record, line_number)
            canonical = json.dumps(record, ensure_ascii=False, sort_keys=True)
            if canonical in seen:
                duplicates += 1
            seen.add(canonical)
            count += 1

    if count < args.min_records:
        raise SystemExit(
            f"Dataset too small: found {count} records; minimum is {args.min_records}. "
            "Add diverse, properly licensed examples before training."
        )

    print(f"Dataset: {path}")
    print(f"Valid records: {count}")
    print(f"Total message characters: {total_chars}")
    print(f"Duplicate records: {duplicates}")
    print("Format validation: PASS")
    print("Note: format validation does not measure quality, balance, factuality, or licensing.")


if __name__ == "__main__":
    main()
