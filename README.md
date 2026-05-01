# chaos-wiki

> An LLM-powered knowledge base, built in a day.
> Drop sources in. Get an organized, linked, queryable wiki out.

Inspired by [Andrej Karpathy's note on LLM knowledge bases](https://twitter.com/karpathy). The idea: you read scattered sources on a topic, you ask a hundred ChatGPT questions, and a month later you have nothing to show for it. A graveyard of bookmarks. This tool fixes that. You feed it the raw stuff you're reading, and an LLM compiles it into a structured Obsidian-ready wiki — summaries, concept articles, backlinks, an index. Then you ask it questions, and the answers get filed back into the wiki so it gets smarter every time you use it.

This particular instance is a knowledge base on **chaos theory and the Lorenz system**.

## What's in the box

```
chaos-wiki/
├── compile.py                # raw/  →  vault/      (LLM-driven pipeline)
├── ask.py                    # CLI: vault + question  →  answer (--save files it back)
├── serve.py                  # web frontend (Flask) + Q&A endpoint
├── templates/                # one Jinja template (article.html)
├── static/                   # style.css + app.js
├── raw/                      # source documents (markdown)
│   ├── 01-lorenz-1963-paper.md
│   ├── 02-butterfly-effect.md
│   ├── 03-lorenz-equations.md
│   ├── 04-strange-attractors.md
│   ├── 05-sensitive-dependence.md
│   ├── 06-bifurcations-routes-to-chaos.md
│   └── 07-applications-of-chaos.md
└── vault/                    # ★ the compiled knowledge base
    ├── index.md
    ├── concepts/             # ~12 wiki articles, fully cross-linked
    ├── sources/              # one summary per raw source, with original preserved
    └── qa/                   # answers from ask.py / serve.py accumulate here
```

The `vault/` you see in this repo is **already compiled** — clone it, open the folder in Obsidian, and you have a working chaos-theory wiki. To regenerate it from `raw/`, run `compile.py` yourself with your own API key (see below).

## Quickstart — view the demo vault

There are three ways to browse the wiki:

### A. The web app (best demo)

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python serve.py
```

Open **http://localhost:5001**. You get a three-column reading interface — sidebar nav, the article, and a live "Ask the wiki" panel that calls Claude over the entire vault and files answers back as new notes. Built with Flask, ~250 lines.

### B. Obsidian

Open `vault/` as a vault in [Obsidian](https://obsidian.md) (File → Open folder as vault). You get the graph view and Obsidian's full set of plugins. Note: filename-style wiki links work better in the web app.

### C. GitHub itself

Just browse `vault/index.md` on GitHub — the markdown renders, and most concept links work as relative file links. Not as nice as the web app, but it requires zero setup for someone visiting your repo.

## Quickstart — run the pipeline yourself

Build a vault from scratch with your own API key:

```bash
git clone https://github.com/<you>/chaos-wiki.git
cd chaos-wiki
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=sk-ant-...
rm -rf vault/  # blow away the prebuilt one
python compile.py
```

You'll get the same shape of vault back, freshly generated. Expect ~1–2 minutes and a few cents of API spend for these 7 sources.

Then ask it questions:

```bash
python ask.py "What is the Lorenz attractor and why does it matter?"
python ask.py "How is chaos different from randomness?" --save
```

The `--save` flag files the answer into `vault/qa/`, so the wiki grows every time you use it.

## How it works

`compile.py` runs a five-step pipeline:

1. **Read** every `.md` in `raw/`
2. **Summarize** each one with an LLM call → `vault/sources/<name>.md`
3. **Extract concepts** — one LLM call over all summaries returns a JSON list of 8–14 concept titles
4. **Write articles** — one LLM call per concept, given the *full raw sources* as context, with instructions to use `[[wiki link]]` syntax for cross-references
5. **Build the index** — `vault/index.md` links everything

`ask.py` loads the entire vault into context, answers the question with inline `[[wiki links]]`, and (optionally) writes the answer back as a new note.

That's it. No vector DB, no chunking, no fancy RAG. At ~100-article scale, modern LLM context windows are plenty — Karpathy's note on this turned out to be right.

## What problem this solves

Learning something deep generates a ton of fragmented artifacts that never consolidate. You read a paper, skim three blog posts, watch a talk, save a GitHub repo, ask Claude five questions in a throwaway chat. A week later you remember "there was a good explanation of X somewhere" and can't find it. The knowledge existed in your head briefly and then evaporated.

Existing tools each solve a piece and miss the whole:
- **Bookmarks** save sources but don't synthesize.
- **Note-taking apps** require *you* to do the writing — a tax most people never pay.
- **Chat tools** synthesize beautifully but forget tomorrow.

This combines all three: LLM as the librarian, summarizer, and writer; markdown vault as the durable substrate; Obsidian as the viewer.

## Configuration

Everything is flag-driven:

```bash
python compile.py --raw-dir raw --vault-dir vault --model claude-sonnet-4-6
python ask.py "..." --vault-dir vault --model claude-sonnet-4-6 --save
```

Default model is `claude-sonnet-4-6`. Use `claude-opus-4-7` for higher quality (more expensive), `claude-haiku-4-5-20251001` for cheaper/faster runs.

## Extending it to your own topic

1. Replace the contents of `raw/` with your own markdown sources.
2. Tweak the prompts in `compile.py` — the strings `SUMMARIZE_PROMPT`, `EXTRACT_CONCEPTS_PROMPT`, `WRITE_ARTICLE_PROMPT` — to mention your topic instead of "chaos theory and the Lorenz system."
3. Run `python compile.py`.

That's literally it. The pipeline is topic-agnostic.

## Roadmap

Things we cut to ship in a day, but would build next:

- **Web article ingestion** — paste a URL, fetch + clean + drop into `raw/`. The Obsidian Web Clipper is a workable manual stand-in for now.
- **Image handling** — pull images out of source articles and reference them from the compiled articles.
- **Vault linter** — find orphan notes, dead links, near-duplicate articles, and concepts that probably deserve their own page.
- **Marp slide export** — generate a slide deck from a topic cluster.
- **Web viewer** — a Flask app for the "live demo" experience instead of requiring Obsidian.

## Credits

- Concept and architecture from [@karpathy](https://twitter.com/karpathy)'s thread on personal LLM knowledge bases.
- Built in one Friday as a vibe-coding exercise.
