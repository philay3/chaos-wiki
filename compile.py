#!/usr/bin/env python3
"""
compile.py — Compile raw sources into an Obsidian-ready knowledge vault.

Pipeline:
  1. Read every .md file in raw/
  2. Summarize each source -> vault/sources/
  3. Extract a list of key concepts across all summaries
  4. Write a wiki article per concept -> vault/concepts/
  5. Generate vault/index.md with backlinks to everything

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    python compile.py
    python compile.py --raw-dir raw --vault-dir vault --model claude-sonnet-4-6
"""

import argparse
import json
import re
from pathlib import Path

from anthropic import Anthropic

DEFAULT_MODEL = "claude-sonnet-4-6"

SUMMARIZE_PROMPT = """You are summarizing a source for a knowledge base on chaos theory and the Lorenz system.

Source filename: {filename}

Source content:
---
{content}
---

Write a concise summary (3-6 sentences) capturing:
- The main subject of the source
- Key concepts, terms, equations, or people mentioned
- What this source is most useful for in the wiki

Output ONLY the summary text. No preamble, no headings."""

EXTRACT_CONCEPTS_PROMPT = """You are building a knowledge base on chaos theory and the Lorenz system.

Below are summaries of every source document. Identify the key CONCEPTS that should each become their own wiki article. A concept should be a noun phrase that's referenced across multiple sources or is important enough to deserve its own page. Include people, mathematical objects, phenomena, and named effects.

Source summaries:
---
{summaries}
---

Output a JSON array of concepts. Each concept has:
  - "title": Title Case (e.g., "Lorenz Attractor")
  - "description": one-sentence description

Aim for 8-14 concepts. Output ONLY the JSON array, no preamble, no code fences:
[
  {{"title": "Lorenz Attractor", "description": "..."}},
  ...
]"""

WRITE_ARTICLE_PROMPT = """You are writing a wiki article about "{concept}" for a knowledge base on chaos theory and the Lorenz system.

Description: {description}

Below are the FULL source documents. Use them as your factual source material:
---
{sources}
---

Other concepts in this wiki (link to these using [[Title]] syntax wherever they're naturally mentioned in your prose):
{other_concepts}

Write the wiki article in markdown. Requirements:
- Start with `# {concept}` as the H1
- Open with a one-paragraph definition / overview
- Use H2 sections for sub-topics (e.g. ## History, ## Mathematical Definition, ## Significance)
- Wherever you naturally mention another wiki concept, wrap it in [[Title]] (use the EXACT titles from the list above)
- Cite source files inline using footnote syntax: [^source-filename]
- End with `## See Also` listing 3-5 most related concepts as bullets, each as [[Title]]
- Length: 200-500 words
- Encyclopedic tone — precise, no fluff

Output ONLY the markdown. No preamble, no code fences."""


def call_llm(client: Anthropic, model: str, prompt: str, max_tokens: int = 2000) -> str:
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text


def slugify(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s


def strip_code_fence(s: str) -> str:
    s = s.strip()
    if s.startswith("```"):
        s = s.split("\n", 1)[1] if "\n" in s else s
        if s.endswith("```"):
            s = s.rsplit("```", 1)[0]
    return s.strip()


def main():
    parser = argparse.ArgumentParser(description="Compile raw/ into an Obsidian vault")
    parser.add_argument("--raw-dir", default="raw")
    parser.add_argument("--vault-dir", default="vault")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    vault_dir = Path(args.vault_dir)
    sources_out = vault_dir / "sources"
    concepts_out = vault_dir / "concepts"
    sources_out.mkdir(parents=True, exist_ok=True)
    concepts_out.mkdir(parents=True, exist_ok=True)

    client = Anthropic()
    model = args.model

    # ---- 1. Read raw sources ----
    print(f"📂 Reading raw sources from {raw_dir}/...")
    raw_files = sorted(f for f in raw_dir.iterdir() if f.suffix == ".md")
    if not raw_files:
        raise SystemExit(f"No .md files found in {raw_dir}/. Add sources first.")
    raw_content = {f.name: f.read_text() for f in raw_files}
    for name, content in raw_content.items():
        print(f"   • {name} ({len(content):,} chars)")

    # ---- 2. Summarize each source ----
    print("\n✍️  Summarizing sources...")
    summaries = {}
    for name, content in raw_content.items():
        summary = call_llm(
            client, model,
            SUMMARIZE_PROMPT.format(filename=name, content=content),
            max_tokens=500,
        )
        summaries[name] = summary
        out = sources_out / name
        out.write_text(
            f"# {name}\n\n## Summary\n\n{summary}\n\n## Original Content\n\n{content}\n"
        )
        print(f"   ✓ {name}")

    # ---- 3. Extract concepts ----
    print("\n🧠 Extracting concepts...")
    summary_block = "\n\n".join(f"### {k}\n{v}" for k, v in summaries.items())
    raw_concepts = call_llm(
        client, model,
        EXTRACT_CONCEPTS_PROMPT.format(summaries=summary_block),
        max_tokens=1500,
    )
    concepts = json.loads(strip_code_fence(raw_concepts))
    print(f"   Found {len(concepts)} concepts:")
    for c in concepts:
        print(f"   • {c['title']}")

    # ---- 4. Write articles ----
    print("\n📝 Writing articles...")
    sources_block = "\n\n".join(
        f"### {name}\n{content}" for name, content in raw_content.items()
    )
    titles = [c["title"] for c in concepts]
    for c in concepts:
        others = "\n".join(f"- {t}" for t in titles if t != c["title"])
        article = call_llm(
            client, model,
            WRITE_ARTICLE_PROMPT.format(
                concept=c["title"],
                description=c["description"],
                sources=sources_block,
                other_concepts=others,
            ),
            max_tokens=2000,
        )
        out = concepts_out / f"{slugify(c['title'])}.md"
        out.write_text(article)
        print(f"   ✓ {c['title']}")

    # ---- 5. Index ----
    print("\n📑 Building index...")
    lines = [
        "# Chaos Theory & Lorenz — Knowledge Base",
        "",
        "Auto-compiled by `compile.py`. Open this folder in [Obsidian](https://obsidian.md) to navigate via backlinks.",
        "",
        "## Concepts",
        "",
    ]
    for c in concepts:
        lines.append(f"- [[{c['title']}]] — {c['description']}")
    lines += ["", "## Sources", ""]
    for name in raw_content:
        lines.append(f"- [[sources/{name[:-3]}|{name}]]")
    (vault_dir / "index.md").write_text("\n".join(lines) + "\n")

    print(f"\n✅ Vault built at {vault_dir}/")
    print(f"   • {len(concepts)} concept articles")
    print(f"   • {len(raw_content)} source summaries")
    print(f"\nNext: open {vault_dir}/ as a vault in Obsidian, or run `python ask.py \"...\"`")


if __name__ == "__main__":
    main()
