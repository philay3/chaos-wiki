#!/usr/bin/env python3
"""
serve.py — Web frontend for the chaos-wiki vault.

Run:
    export ANTHROPIC_API_KEY=sk-ant-...
    python serve.py

Then visit http://localhost:5001
"""

import re
from datetime import datetime
from pathlib import Path

import markdown as md
from anthropic import Anthropic
from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

# ── Config ──────────────────────────────────────────────────────────────────
VAULT_DIR = Path("vault")
MODEL = "claude-sonnet-4-6"
ASK_PROMPT = """You are a research assistant answering a question using a knowledge base on chaos theory and the Lorenz system.

Below is the entire vault — concept articles and source summaries. Use them as your source of truth. If something isn't in the vault, say so honestly rather than inventing facts.

VAULT:
---
{vault}
---

QUESTION: {question}

Write your answer as a markdown document.
- Start with `# Q: {question}` as the H1
- Write a clear, well-structured answer
- Wrap any concept that has its own article in [[Title]] so the user can click through
- End with a `## Sources Used` section listing the article files you drew on, as bullets
- Be honest about gaps in the vault if the question can't be fully answered."""

app = Flask(__name__)
client = Anthropic()


# ── Vault helpers ───────────────────────────────────────────────────────────
def slugify(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s


def list_files(subdir: str) -> list[dict]:
    """Return [{title, slug, filename}] for every .md file in vault/<subdir>/."""
    folder = VAULT_DIR / subdir
    if not folder.exists():
        return []
    out = []
    for f in sorted(folder.iterdir()):
        if f.suffix != ".md":
            continue
        title = read_title(f)
        out.append({"title": title, "slug": f.stem, "filename": f.name})
    return out


def read_title(path: Path) -> str:
    """Return the first H1 heading in the file, or fallback to humanized filename."""
    try:
        for line in path.read_text().splitlines():
            line = line.strip()
            if line.startswith("# "):
                return line[2:].strip()
    except FileNotFoundError:
        pass
    return path.stem.replace("-", " ").title()


def build_concept_map() -> dict[str, str]:
    """Map { lowercase title : slug } for every concept article — used for [[link]] resolution."""
    return {c["title"].lower(): c["slug"] for c in list_files("concepts")}


def resolve_wiki_links(html: str) -> str:
    """Replace [[Title]] and [[Title|alias]] in already-rendered HTML with proper links."""
    concepts = build_concept_map()

    def repl(match: re.Match) -> str:
        target = match.group(1).strip()
        alias = match.group(2).strip() if match.group(2) else target
        # Cross-section links: [[sources/01-foo|01-foo.md]] or [[qa/...|...]]
        if "/" in target:
            section, slug = target.split("/", 1)
            slug = slug.split("#")[0]  # strip anchors
            if section == "sources":
                return f'<a class="wiki-link" href="/s/{slug}">{alias}</a>'
            if section == "qa":
                return f'<a class="wiki-link" href="/q/{slug}">{alias}</a>'
        # Concept link
        slug = concepts.get(target.lower())
        if slug:
            return f'<a class="wiki-link" href="/c/{slug}">{alias}</a>'
        # Unknown target — render as broken link
        return f'<span class="wiki-link wiki-link--broken" title="No article yet">{alias}</span>'

    return re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", repl, html)


def render_md(path: Path) -> str:
    """Render a markdown file to HTML and resolve all [[wiki links]]."""
    text = path.read_text()
    html = md.markdown(
        text,
        extensions=["fenced_code", "tables", "footnotes", "attr_list"],
    )
    return resolve_wiki_links(html)


def vault_corpus() -> str:
    """Concatenate every .md in the vault for use as Q&A context."""
    parts = []
    for f in sorted(VAULT_DIR.rglob("*.md")):
        rel = f.relative_to(VAULT_DIR)
        parts.append(f"### {rel}\n\n{f.read_text()}")
    return "\n\n".join(parts)


def sidebar_data() -> dict:
    """Data passed to every page for the left nav."""
    return {
        "concepts": list_files("concepts"),
        "sources": list_files("sources"),
        "qa": list_files("qa"),
    }


# ── Routes ──────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    index_path = VAULT_DIR / "index.md"
    if index_path.exists():
        return render_template(
            "article.html",
            section="index",
            slug="index",
            title="Chaos Theory & Lorenz",
            content=render_md(index_path),
            sidebar=sidebar_data(),
        )
    # Fallback: redirect to first concept
    concepts = list_files("concepts")
    if concepts:
        return redirect(url_for("concept", slug=concepts[0]["slug"]))
    abort(404)


@app.route("/c/<slug>")
def concept(slug: str):
    path = VAULT_DIR / "concepts" / f"{slug}.md"
    if not path.exists():
        abort(404)
    return render_template(
        "article.html",
        section="concepts",
        slug=slug,
        title=read_title(path),
        content=render_md(path),
        sidebar=sidebar_data(),
    )


@app.route("/s/<slug>")
def source(slug: str):
    path = VAULT_DIR / "sources" / f"{slug}.md"
    if not path.exists():
        abort(404)
    return render_template(
        "article.html",
        section="sources",
        slug=slug,
        title=read_title(path),
        content=render_md(path),
        sidebar=sidebar_data(),
    )


@app.route("/q/<slug>")
def qa(slug: str):
    path = VAULT_DIR / "qa" / f"{slug}.md"
    if not path.exists():
        abort(404)
    return render_template(
        "article.html",
        section="qa",
        slug=slug,
        title=read_title(path),
        content=render_md(path),
        sidebar=sidebar_data(),
    )


@app.route("/ask", methods=["POST"])
def ask():
    """Handle a Q&A submission: call the LLM, save to vault/qa/, return the rendered answer."""
    question = (request.json or {}).get("question", "").strip()
    if not question:
        return jsonify({"error": "Empty question"}), 400

    vault = vault_corpus()
    resp = client.messages.create(
        model=MODEL,
        max_tokens=2500,
        messages=[
            {"role": "user", "content": ASK_PROMPT.format(vault=vault, question=question)}
        ],
    )
    answer_md = resp.content[0].text

    # File the answer back into vault/qa/
    qa_dir = VAULT_DIR / "qa"
    qa_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    slug_q = slugify(question)[:60].strip("-")
    slug = f"{timestamp}-{slug_q}" if slug_q else timestamp
    out_path = qa_dir / f"{slug}.md"
    out_path.write_text(answer_md)

    # Render to HTML for display
    answer_html = resolve_wiki_links(
        md.markdown(answer_md, extensions=["fenced_code", "tables", "footnotes"])
    )

    return jsonify(
        {
            "slug": slug,
            "title": read_title(out_path),
            "html": answer_html,
            "url": url_for("qa", slug=slug),
        }
    )


# ── Main ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    if not VAULT_DIR.exists():
        raise SystemExit(f"Vault not found at {VAULT_DIR}/. Run `python compile.py` first.")
    print("✨ chaos-wiki running at http://localhost:5001")
    app.run(host="127.0.0.1", port=5001, debug=True)
