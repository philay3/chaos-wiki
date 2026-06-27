# LLM Wiki

> Feed it the raw stuff you are reading on any topic. Get back a structured, cross-linked, queryable knowledge base.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Built with Claude](https://img.shields.io/badge/built%20with-Claude-d97757)

<!-- Drop a screenshot or short GIF of the web app here. It is the single biggest upgrade you can make to this README. -->
<!-- ![LLM Wiki web app](docs/screenshot.png) -->

You read a paper, skim three blog posts, watch a talk, star a repo, and ask an LLM a dozen questions in a throwaway chat. A week later you remember there was a good explanation of something somewhere, and you cannot find it. The knowledge lived in your head for an afternoon and then evaporated.

LLM Wiki turns that scattered reading into something durable. Drop your sources into a folder and the pipeline compiles them into an Obsidian-ready vault: one summary per source, a set of cross-linked concept articles, and an index that ties it together. Then you ask it questions, and each answer gets filed back into the vault as a new note, so the knowledge base gets deeper every time you use it.

No vector database, no chunking, no RAG machinery. At the scale of a personal wiki (roughly 100 articles), a modern context window holds the entire thing at once. [Karpathy's note](https://twitter.com/karpathy) on building knowledge bases this way turned out to be right.

**This repo ships with a working demo:** a knowledge base on chaos theory and the Lorenz system, already compiled from 7 sources. Clone it, open `vault/` in Obsidian or start the web app, and you have a real wiki to explore before you ever point the tool at your own material.

## Contents

- [Features](#features)
- [Quickstart](#quickstart)
- [How it works](#how-it-works)
- [Build a wiki on your own topic](#build-a-wiki-on-your-own-topic)
- [Configuration](#configuration)
- [Project layout](#project-layout)
- [Roadmap](#roadmap)
- [Credits](#credits)

## Features

- **Topic-agnostic.** The pipeline does not care what you feed it. Swap the contents of `raw/`, adjust a few prompt strings, and you have a wiki on anything.
- **LLM as librarian.** It summarizes every source, decides which concepts deserve their own article, writes those articles, and links them together.
- **Plain markdown vault.** Output is an Obsidian vault of portable `.md` files with `[[wiki links]]`. No proprietary format, no lock-in, readable in ten years.
- **A wiki that grows.** Questions you ask are answered over the full vault and filed back as new notes, so the base compounds instead of resetting every session.
- **Three ways to read it.** A Flask web app, Obsidian, or plain GitHub. Pick whichever fits.
- **No RAG infrastructure.** The whole vault goes into context. There is nothing to index, embed, or maintain.

## Quickstart

### Prerequisites

- Python 3.10 or newer
- An Anthropic API key

### Option A: the web app (best demo)

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python serve.py
```

Open http://localhost:5001. You get a three-column reading interface: sidebar navigation, the article, and a live panel that asks Claude over the entire vault and files each answer back as a new note. Flask, about 250 lines.

### Option B: Obsidian

Open `vault/` as a vault in [Obsidian](https://obsidian.md) (File → Open folder as vault). You get the graph view and the full plugin ecosystem. Filename-style wiki links resolve more cleanly in the web app, but the vault works either way.

### Option C: GitHub

Browse `vault/index.md` right here. The markdown renders and most concept links work as relative file links. Zero setup for anyone visiting the repo.

## How it works

`compile.py` runs a five-step pipeline from `raw/` to `vault/`.

```mermaid
flowchart TD
    A["raw/ source documents"] --> B["Summarize each source"]
    B --> C["vault/sources/"]
    C --> D["Extract a concept list"]
    D --> E["Write one article per concept"]
    A -. "full sources as context" .-> E
    E --> F["vault/concepts/"]
    F --> G["Build the index"]
    G --> H["vault/index.md"]
```

1. **Read** every `.md` file in `raw/`.
2. **Summarize** each one with an LLM call, writing the result to `vault/sources/`.
3. **Extract concepts** in a single call over all the summaries, which returns a list of 8 to 14 concept titles.
4. **Write articles**, one call per concept, each given the full raw sources as context with instructions to cross-reference using `[[wiki link]]` syntax.
5. **Build the index** so `vault/index.md` links everything together.

Asking questions is just as simple. `ask.py` loads the entire vault into context, answers your question with inline `[[wiki links]]`, and optionally writes that answer back as a new note in `vault/qa/`.

```bash
python ask.py "What is the Lorenz attractor and why does it matter?"
python ask.py "How is chaos different from randomness?" --save
```

The `--save` flag is what makes the wiki compound: every answer becomes part of the base the next question is answered against.

## Build a wiki on your own topic

The chaos theory vault is just the bundled example. Pointing the tool at your own material takes three steps.

1. Replace the contents of `raw/` with your own markdown sources.
2. Edit the prompt strings in `compile.py` (`SUMMARIZE_PROMPT`, `EXTRACT_CONCEPTS_PROMPT`, `WRITE_ARTICLE_PROMPT`) to name your topic instead of chaos theory and the Lorenz system.
3. Regenerate the vault.

```bash
git clone https://github.com/<you>/chaos-wiki.git
cd chaos-wiki
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=sk-ant-...
rm -rf vault/        # clear the prebuilt demo
python compile.py
```

For the 7 demo sources, expect a minute or two of runtime and a few cents of API spend. Then ask it questions with `ask.py` and watch `vault/qa/` fill up.

## Configuration

Everything is flag-driven.

```bash
python compile.py --raw-dir raw --vault-dir vault --model claude-sonnet-4-6
python ask.py "..." --vault-dir vault --model claude-sonnet-4-6 --save
```

The default model is `claude-sonnet-4-6`. Swap in `claude-opus-4-8` for higher quality at higher cost, or `claude-haiku-4-5-20251001` for cheaper and faster runs.

## Project layout

```
.
├── compile.py            # raw/  ->  vault/   (the LLM pipeline)
├── ask.py                # CLI: vault + question -> answer  (--save files it back)
├── serve.py              # Flask web app + Q&A endpoint
├── templates/            # article.html (Jinja)
├── static/               # style.css + app.js
├── raw/                  # source documents you feed in
└── vault/                # the compiled knowledge base
    ├── index.md
    ├── concepts/         # cross-linked wiki articles
    ├── sources/          # one summary per source, original preserved
    └── qa/               # answers from ask.py and the web app accumulate here
```

The `vault/` in this repo is already compiled. Clone it and it works immediately. Delete it and run `compile.py` to regenerate from `raw/`.

## Roadmap

Things cut to ship the first version, in rough priority order:

- **Web article ingestion.** Paste a URL, fetch and clean it, drop it into `raw/`. The Obsidian Web Clipper is a workable manual stand-in for now.
- **Image handling.** Pull images out of source articles and reference them from the compiled ones.
- **Vault linter.** Find orphan notes, dead links, near-duplicate articles, and concepts that probably deserve their own page.
- **Marp slide export.** Generate a slide deck from a cluster of related articles.

## Credits

- Concept and architecture from [@karpathy](https://twitter.com/karpathy)'s thread on personal LLM knowledge bases.
- The bundled vault is a knowledge base on chaos theory and the Lorenz system, built as a one-day vibe-coding exercise.

## License

MIT. See [LICENSE](LICENSE).
