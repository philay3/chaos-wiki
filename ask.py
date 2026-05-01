#!/usr/bin/env python3
"""
ask.py — Ask a question against the compiled vault.

The agent loads the whole vault as context, answers your question with
inline [[wiki links]] back to relevant articles, and (optionally) files
the answer back into the vault under qa/ so your knowledge base
compounds with every question you ask.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    python ask.py "What is the Lorenz attractor and why does it matter?"
    python ask.py "How is chaos different from randomness?" --save
"""

import argparse
from datetime import datetime
from pathlib import Path

from anthropic import Anthropic

DEFAULT_MODEL = "claude-sonnet-4-6"

ANSWER_PROMPT = """You are a research assistant answering a question using a knowledge base on chaos theory and the Lorenz system.

Below is the entire vault — concept articles and source summaries. Use them as your source of truth. If something isn't in the vault, say so honestly rather than inventing facts.

VAULT:
---
{vault}
---

QUESTION: {question}

Write your answer as a markdown document.
- Start with `# Q: {question}` as the H1
- Write a clear, well-structured answer
- Wrap any concept that has its own article in [[Title]] so the user can click through in Obsidian
- End with a `## Sources Used` section listing the article files you drew on, as bullets
- Be honest about gaps in the vault if the question can't be fully answered."""


def load_vault(vault_dir: Path) -> str:
    parts = []
    for f in sorted(vault_dir.rglob("*.md")):
        rel = f.relative_to(vault_dir)
        parts.append(f"### {rel}\n\n{f.read_text()}")
    return "\n\n".join(parts)


def slugify(s: str, max_len: int = 60) -> str:
    s = "".join(c if c.isalnum() or c in " -" else "" for c in s.lower())
    s = "-".join(s.split())
    return s[:max_len].strip("-")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question", help="Your question")
    parser.add_argument("--vault-dir", default="vault")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--save", action="store_true",
                        help="File the answer back into vault/qa/ for compounding knowledge")
    args = parser.parse_args()

    vault_dir = Path(args.vault_dir)
    if not vault_dir.exists():
        raise SystemExit(f"Vault not found at {vault_dir}/. Run `python compile.py` first.")

    client = Anthropic()
    vault = load_vault(vault_dir)

    print(f"🤔 {args.question}")
    print(f"📚 Vault loaded: {len(vault):,} chars\n")

    resp = client.messages.create(
        model=args.model,
        max_tokens=2500,
        messages=[{"role": "user", "content": ANSWER_PROMPT.format(vault=vault, question=args.question)}],
    )
    answer = resp.content[0].text
    print(answer)

    if args.save:
        qa_dir = vault_dir / "qa"
        qa_dir.mkdir(exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d-%H%M")
        out = qa_dir / f"{timestamp}-{slugify(args.question)}.md"
        out.write_text(answer)
        print(f"\n💾 Filed back into vault: {out}")


if __name__ == "__main__":
    main()
