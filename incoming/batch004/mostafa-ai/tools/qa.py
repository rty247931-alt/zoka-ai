#!/usr/bin/env python3
"""QA, de-duplication, leakage check and report for chat-format JSONL datasets.

Example:
  python tools/qa.py --train data/train.jsonl data/batch_001.jsonl \
      --val data/validation.jsonl --out reports --merge data/train_clean.jsonl

Optional sidecar metadata: for every <name>.jsonl a file <name>.meta.jsonl may exist,
one line per example: {"line": N, "topic": "...", "lang": "...", "tags": [...],
"source": "..."} (N = 1-based line number in the data file).
"""
import argparse
import collections
import json
import os
import re
import statistics
import unicodedata

DIAC = re.compile(r"[\u064B-\u0652\u0670\u0640]")
AR_L = re.compile(r"[\u0600-\u06FF]")
LAT_L = re.compile(r"[A-Za-z\u00C0-\u00FF]")
ESC_NL = re.compile(r"\\n")  # literal backslash followed by n


def norm(t):
    t = unicodedata.normalize("NFKC", t).lower()
    t = DIAC.sub("", t)
    t = re.sub("[أإآ]", "ا", t).replace("ى", "ي").replace("ة", "ه")
    return t


def shingles(t):
    w = re.findall(r"\w+", norm(t))
    if not w:
        return frozenset()
    n = min(3, len(w))
    return frozenset(tuple(w[i:i + n]) for i in range(len(w) - n + 1))


def jacc(a, b):
    if not a or not b:
        return 0.0
    i = len(a & b)
    return i / (len(a) + len(b) - i)


def lang_bucket(text):
    a = len(AR_L.findall(text))
    l = len(LAT_L.findall(text))
    if a + l == 0:
        return "other"
    if a / (a + l) > 0.7:
        return "arabic-script"
    if l / (a + l) > 0.7:
        return "latin-script"
    return "mixed"


def load(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append((n, json.loads(line), None))
            except Exception as e:  # noqa
                out.append((n, None, f"invalid JSON: {e}"))
    return out


def load_meta(path):
    mp = re.sub(r"\.jsonl$", ".meta.jsonl", path)
    meta = {}
    if os.path.exists(mp) and mp != path:
        for _, o, err in load(mp):
            if o and "line" in o:
                meta[o["line"]] = o
    return meta


def validate(obj):
    if not isinstance(obj, dict) or not isinstance(obj.get("messages"), list) or not obj["messages"]:
        return ["missing messages list"]
    msgs = obj["messages"]
    p = []
    for i, m in enumerate(msgs):
        if (not isinstance(m, dict) or m.get("role") not in ("user", "assistant")
                or not isinstance(m.get("content"), str) or not m["content"].strip()):
            p.append(f"bad message #{i}")
    if p:
        return p
    if msgs[0]["role"] != "user":
        p.append("first role is not user")
    if msgs[-1]["role"] != "assistant":
        p.append("last role is not assistant")
    if any(msgs[i]["role"] == msgs[i - 1]["role"] for i in range(1, len(msgs))):
        p.append("roles do not alternate")
    if any(ESC_NL.search(m["content"]) and "\n" not in m["content"] for m in msgs):
        p.append("literal \\n without real newlines (double-escaped?)")
    return p


def fix_escaped_newlines(obj):
    for m in obj["messages"]:
        c = m["content"]
        if ESC_NL.search(c) and "\n" not in c:
            m["content"] = c.replace("\\n", "\n")
    return obj


def prompt_text(obj):
    return "\n".join(m["content"] for m in obj["messages"] if m["role"] == "user")


def full_text(obj):
    return "\n".join(m["content"] for m in obj["messages"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", nargs="+", required=True)
    ap.add_argument("--val", nargs="*", default=[])
    ap.add_argument("--out", default="reports")
    ap.add_argument("--merge", help="write cleaned merged train file here")
    ap.add_argument("--near-dup", type=float, default=0.7, help="Jaccard threshold on prompts")
    ap.add_argument("--leak", type=float, default=0.6, help="Jaccard threshold train-vs-val")
    ap.add_argument("--fix-escaped-newlines", action="store_true",
                    help="convert double-escaped \\n to real newlines instead of dropping")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    # validation set
    val = []
    val_problems = []
    for path in a.val:
        for n, o, err in load(path):
            if err or validate(o):
                val_problems.append((path, n, err or "; ".join(validate(o))))
                continue
            val.append((path, n, o, shingles(prompt_text(o)), norm(m_last(o))))

    kept, dropped = [], []
    index = collections.defaultdict(list)
    exact = {}
    per_file = collections.OrderedDict()
    meta_rows = []

    for path in a.train:
        meta = load_meta(path)
        stat = collections.Counter()
        for n, o, err in load(path):
            stat["lines"] += 1
            tag = f"{os.path.basename(path)}:{n}"
            if err:
                dropped.append((tag, err)); stat["dropped"] += 1; continue
            probs = validate(o)
            if probs and a.fix_escaped_newlines and probs == ["literal \\n without real newlines (double-escaped?)"]:
                o = fix_escaped_newlines(o); probs = validate(o); stat["fixed_newlines"] += 1
            if probs:
                dropped.append((tag, "; ".join(probs))); stat["dropped"] += 1; continue
            sh = shingles(prompt_text(o))
            key = norm(prompt_text(o)).strip()
            reason = None
            for vp, vn, vo, vsh, vans in val:
                if key == norm(prompt_text(vo)).strip() or jacc(sh, vsh) >= a.leak or norm(m_last(o)) == vans:
                    reason = f"leak vs validation ({os.path.basename(vp)}:{vn})"; break
            if not reason and key in exact:
                reason = f"exact duplicate of {exact[key]}"
            if not reason:
                counts = collections.Counter()
                for s in sh:
                    for j in index[s]:
                        counts[j] += 1
                for j, c in counts.items():
                    if jacc(sh, kept[j][3]) >= a.near_dup:
                        reason = f"near duplicate of {kept[j][0]}"; break
            if reason:
                dropped.append((tag, reason)); stat["dropped"] += 1; continue
            idx = len(kept)
            kept.append((tag, o, meta.get(n), sh))
            exact[key] = tag
            for s in sh:
                index[s].append(idx)
            stat["kept"] += 1
        per_file[os.path.basename(path)] = stat

    # statistics
    langs = collections.Counter(lang_bucket(full_text(o)) for _, o, _, _ in kept)
    turns = collections.Counter(sum(1 for m in o["messages"] if m["role"] == "user") for _, o, _, _ in kept)
    alen = [len(m["content"]) for _, o, _, _ in kept for m in o["messages"] if m["role"] == "assistant"]
    topics = collections.Counter((mt or {}).get("topic", "(no metadata)") for _, _, mt, _ in kept)
    mlangs = collections.Counter((mt or {}).get("lang", "(no metadata)") for _, _, mt, _ in kept)
    tags = collections.Counter(t for _, _, mt, _ in kept for t in (mt or {}).get("tags", []))
    reasons = collections.Counter(re.sub(r"\(.*|of .*", "", r).strip() for _, r in dropped)

    L = []
    w = L.append
    w("# Dataset QA report\n")
    w(f"- Kept examples: **{len(kept)}**  |  Dropped: **{len(dropped)}**  |  Validation examples used for leakage check: **{len(val)}**\n")
    w("## Per file\n")
    w("| file | lines | kept | dropped |\n|---|---|---|---|")
    for f, s in per_file.items():
        w(f"| {f} | {s['lines']} | {s['kept']} | {s['dropped']} |")
    w("\n## Dropped by reason\n")
    for r, c in reasons.most_common():
        w(f"- {r}: {c}")
    if dropped:
        w("\nDetails (first 40):\n")
        for t, r in dropped[:40]:
            w(f"- `{t}` — {r}")
    w("\n## Script / language (by letters, heuristic)\n")
    for k, c in langs.most_common():
        w(f"- {k}: {c}")
    w("\nLatin-script mixes English/Spanish/French etc.; use metadata `lang` for exact labels.\n")
    w("## Language label (metadata)\n")
    for k, c in mlangs.most_common():
        w(f"- {k}: {c}")
    w("\n## Topics (metadata)\n")
    for k, c in topics.most_common():
        w(f"- {k}: {c}")
    w("\n## Tags (metadata)\n")
    for k, c in tags.most_common():
        w(f"- {k}: {c}")
    w("\n## Conversation shape\n")
    for k in sorted(turns):
        w(f"- {k} user turn(s): {turns[k]}")
    if alen:
        w(f"- assistant answer length (chars): median {int(statistics.median(alen))}, min {min(alen)}, max {max(alen)}")
    if val_problems:
        w("\n## Validation file problems\n")
        for p, n, e in val_problems:
            w(f"- {os.path.basename(p)}:{n} — {e}")
    w("\n## Needs human review\n")
    w("- Factual and linguistic correctness of every example (this tool checks structure, duplication and leakage only).")
    w("- Dialect naturalness (Egyptian especially) by a native speaker.")
    w("- Any external data you add: record source and license before use.")
    w("- Nothing here shows the model is trained: training and evaluation have not been run.")

    rp = os.path.join(a.out, "report.md")
    with open(rp, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    with open(os.path.join(a.out, "dropped.jsonl"), "w", encoding="utf-8") as f:
        for t, r in dropped:
            f.write(json.dumps({"where": t, "reason": r}, ensure_ascii=False) + "\n")
    if a.merge:
        with open(a.merge, "w", encoding="utf-8") as f:
            for _, o, _, _ in kept:
                f.write(json.dumps(o, ensure_ascii=False) + "\n")
    print("\n".join(L))


def m_last(o):
    return o["messages"][-1]["content"]


if __name__ == "__main__":
    main()
