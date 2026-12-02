# Batch004 import review

Imported on 2026-12-02 from the isolated `review/batch004` branch.

# Dataset QA report

- Kept examples: **208**  |  Dropped: **0**  |  Validation examples used for leakage check: **8**

## Per file

| file | lines | kept | dropped |
|---|---|---|---|
| batch_001.jsonl | 29 | 29 | 0 |
| batch_002.jsonl | 60 | 60 | 0 |
| batch_003.jsonl | 50 | 50 | 0 |
| batch_004.jsonl | 69 | 69 | 0 |

## Dropped by reason


## Script / language (by letters, heuristic)

- latin-script: 97
- arabic-script: 89
- mixed: 22

Latin-script mixes English/Spanish/French etc.; use metadata `lang` for exact labels.

## Language label (metadata)

- en: 95
- ar-msa: 58
- ar-eg: 53
- es: 1
- fr: 1

## Topics (metadata)

- programming-python: 30
- programming-debug: 20
- honesty-unknown: 14
- programming-javascript: 10
- programming-sql: 9
- algorithms: 6
- geography: 5
- programming-git: 5
- programming-css: 5
- programming-security: 5
- technology: 4
- science-physics: 4
- history: 3
- web-basics: 3
- programming-react: 3
- data-structures: 3
- software-design: 3
- game-dev: 3
- math-algebra: 2
- math-word-problem: 2
- languages-other: 2
- science-astronomy: 2
- math-geometry: 2
- science-biology: 2
- science-chemistry: 2
- writing-messages: 2
- programming-oop: 2
- programming-linux: 2
- programming-devops: 2
- safety-refusal: 2
- career-learning: 2
- programming-typescript: 2
- programming-node: 2
- programming-java: 2
- study-skills: 1
- programming-learning: 1
- logic-patterns: 1
- logic-reasoning: 1
- programming-concepts: 1
- health-misinformation: 1
- language-learning: 1
- language-culture: 1
- translation: 1
- math-percent: 1
- math-number-theory: 1
- math-fractions: 1
- math-probability: 1
- math-units: 1
- math-systems: 1
- computer-science: 1
- science-earth: 1
- honesty-sycophancy: 1
- writing-editing: 1
- summarization: 1
- career: 1
- relationships: 1
- personal-finance: 1
- clarification: 1
- research-skills: 1
- health-general: 1
- logic-puzzle: 1
- programming-tools: 1
- programming-regex: 1
- programming-testing: 1
- code-review: 1
- learning-path: 1
- programming-html: 1
- programming-c: 1
- programming-cpp: 1
- programming-csharp: 1
- programming-go: 1
- programming-rust: 1
- programming-kotlin: 1
- programming-bash: 1
- networking: 1

## Tags (metadata)

- code: 92
- explain-simple: 39
- compare: 27
- debug: 20
- multi-turn: 19
- follow-up: 17
- python: 15
- advice: 14
- idk: 14
- step-by-step: 14
- common-mistake: 14
- how-to: 11
- fact: 9
- security: 7
- javascript: 5
- advanced: 5
- best-practice: 5
- uncertainty: 4
- async: 4
- reasoning: 3
- analysis: 3
- no-fabrication: 3
- real-time: 2
- private-info: 2
- future: 2
- translation: 2
- other-language: 2
- long: 2
- dialect: 2
- safety: 2
- draft: 2
- formal: 2
- list: 2
- algorithm: 2
- design: 2
- refusal: 2
- performance: 2
- mobile: 2
- web: 2
- analogy: 1
- fact-check: 1
- correction: 1
- false-premise: 1
- health-misinformation: 1
- misconception: 1
- finance: 1
- missing-input: 1
- estimate: 1
- health: 1
- legal: 1
- no-sycophancy: 1
- math: 1
- rewrite: 1
- summary: 1
- asks-clarification: 1
- error-handling: 1
- react: 1
- git: 1
- caution: 1
- comparison: 1
- review: 1
- sql: 1
- http: 1
- environment: 1
- dom: 1
- browser: 1
- accessibility: 1
- responsive: 1
- concurrency: 1
- godot: 1
- unity: 1
- recent-info: 1
- project: 1
- workflow: 1
- api-design: 1

## Conversation shape

- 1 user turn(s): 189
- 2 user turn(s): 16
- 3 user turn(s): 3
- assistant answer length (chars): median 298, min 11, max 595

## Needs human review

- Factual and linguistic correctness of every example (this tool checks structure, duplication and leakage only).
- Dialect naturalness (Egyptian especially) by a native speaker.
- Any external data you add: record source and license before use.
- Nothing here shows the model is trained: training and evaluation have not been run.


## Review notes

- All four source JSONL files parsed and had valid alternating user/assistant messages.
- The package QA report retained 208/208 examples, dropped 0, and checked against the 8 held-out validation examples.
- No exact prompt duplicates were found within Batch004 or against the existing 500-record training set.
- Metadata rows align with the 208 examples and label their source as original/authored for this project; that provenance claim is not independently verified.
- This is still draft training material. Human factual review and code execution tests remain necessary. Validation data remains separate and unchanged.
