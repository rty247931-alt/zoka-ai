# Mostafa AI instruction data

The fine-tuning pipeline expects UTF-8 JSONL: one object per line, with a `messages` array containing `role` and `content` strings.

Example:

```json
{"messages":[{"role":"user","content":"ما عاصمة مصر؟"},{"role":"assistant","content":"القاهرة."}]}
```

Guidelines:
- Include high-quality Arabic (including Egyptian and Modern Standard Arabic), English, and other target languages.
- Include varied task types: explanations, reasoning, summarization, translation, coding, and question answering.
- Keep examples accurate, natural, and diverse; remove duplicates and contradictory answers.
- Use only data that is explicitly licensed for the intended training and distribution, or that you have permission to use.
- Record each source, license, collection date, and any preprocessing in a separate dataset manifest.
- Never include passwords, private messages, customer records, or other sensitive personal information.
- Keep a separate held-out evaluation set; do not train on it.

The small examples in README.md are format demonstrations only, not a training dataset.
