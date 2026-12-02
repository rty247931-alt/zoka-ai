"""A minimal UTF-8 byte tokenizer.

Every byte is one token (0..255). This keeps the first prototype simple
and supports Arabic and English without a separate vocabulary file.
"""

class ByteTokenizer:
    vocab_size = 256

    def encode(self, text: str) -> list[int]:
        return list(text.encode("utf-8"))

    def decode(self, tokens: list[int]) -> str:
        return bytes(int(t) % 256 for t in tokens).decode("utf-8", errors="replace")
