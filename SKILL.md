---
name: knowledgedigest
version: 0.4.0
description: Portable local knowledge database with SQLite FTS5 BM25 search, PySide6 desktop GUI, stdlib web viewer, and optional LLM summarization.
---

# KnowledgeDigest — Product Skill

## Purpose & When to Use

Use **KnowledgeDigest** (`v0.4.0`) when an AI agent or human user needs to:
- Ingest and chunk local documents (`PDF`, `DOCX`, `HTML`, `TXT`, `MD`) into a portable SQLite database.
- Run deterministic, local-first full-text searches with **SQLite FTS5** and **BM25** relevance ranking (`search-all`, `search`, `search-wikis`).
- Inspect corpus health, indexed directories, and queue counts (`status`, `queue`).
- Optionally launch the local 3-panel PySide6 desktop GUI (`--gui`) or loopback web viewer (`--web`), or run explicit opt-in summarization (`summarize` / `summarize --flash`).

**Boundaries & What KnowledgeDigest Does Not Do:**
- Core parsing, chunking, and FTS5 search run locally against SQLite without an LLM provider.
- Optional `summarize` sends selected chunks and prompts to Anthropic (default) or Google GenAI (`--flash`), or Ollama/custom endpoints via the Python API.
- The web viewer binds to `127.0.0.1` over plain HTTP (no TLS, no user authentication) and is intended for local loopback use only.
- The desktop GUI is currently German-only and has no language selector.

## Installation & Prerequisites

- **Python:** `>=3.10` (tested on `3.10`–`3.13`)
- **Install core package:**
  ```bash
  pip install -e .
  ```
- **Install with extractors, GUI, and LLM extras:**
  ```bash
  pip install -e ".[all]"
  ```
- Optional extraction packages (`extract`): `pdfplumber`, `PyPDF2`, `python-docx`, `beautifulsoup4`.
- Optional GUI packages (`gui`): `PySide6`, `pypdfium2`.
- Optional LLM clients (`llm`): `anthropic`, `google-genai`.

## Configuration Discovery

Configuration filename: `knowledgedigest.json` (there is **no** `--config` CLI flag). Lookup order:
1. Current working directory (`./knowledgedigest.json`)
2. Package `data/` directory
3. `%APPDATA%/KnowledgeDigest/` (Windows, when `APPDATA` is set)
4. `$XDG_CONFIG_HOME/knowledgedigest/` or `~/.config/knowledgedigest/`

Python callers can specify a config file explicitly via `get_config(Path("/path/to/knowledgedigest.json"))` and set `db_path` to a user-writable SQLite file.

## Deterministic CLI Calls

| Task | Command | Notes |
|---|---|---|
| Show CLI help | `python -m KnowledgeDigest --help` | Also via `knowledgedigest --help` |
| Corpus status (JSON) | `python -m KnowledgeDigest status` | Returns `db_path`, `db_size_kb`, `documents`, `queue`, `indexed_directories` |
| Ingest directory | `python -m KnowledgeDigest ingest /path/to/docs --recursive --no-archive` | Omit `--no-archive` to move processed originals to `archive/` |
| Ingest single file | `python -m KnowledgeDigest ingest /path/to/doc.pdf` | Extracts text, chunks (~350 words), updates FTS5 |
| Unified FTS5 search | `python -m KnowledgeDigest search-all "query" --limit 10` | Searches documents, skills, and wikis with BM25 |
| List/inspect skills | `python -m KnowledgeDigest search "topic" --limit 10` | Searches indexed BACH skills |
| Check queue status | `python -m KnowledgeDigest queue` | Returns JSON counts (`pending`, `done`, `error`) |
| Summarize queue (opt-in) | `python -m KnowledgeDigest summarize --limit 10` | Anthropic default (`ANTHROPIC_API_KEY`); `--flash` uses Google GenAI (`GEMINI_API_KEY`) |
| Deduplicate on disk | `python -m KnowledgeDigest deduplicate --yes` | Moves duplicate files (by content hash) to `_Papierkorb` |
| Launch Desktop GUI | `python -m KnowledgeDigest --gui` | Requires `gui` extra and display |
| Launch Web Viewer | `python -m KnowledgeDigest --web --port 8787 --db /path/to/knowledge.db --no-browser` | Loopback HTTP (`127.0.0.1`), routes `/`, `/summaries`, `/browse`, `/search`, `/folders`, `/doc/<id>`, `/api/status` |

## Python API Usage & Readback Verification

```python
from pathlib import Path
from KnowledgeDigest import KnowledgeDigest
from KnowledgeDigest.config import get_config

cfg = get_config(Path("knowledgedigest.json"))
kd = KnowledgeDigest(db_path=Path("knowledge.db"), config=cfg)

ingest_stats = kd.ingest("/path/to/docs", archive=False, recursive=True)
assert ingest_stats.get("errors", 0) == 0

hits = kd.search_all("transformer architecture", limit=5)
status = kd.get_status()
assert status["documents"]["total_documents"] >= 0
kd.close()
```

**Exit Codes & Error Handling:**
- `0`: Command completed cleanly.
- `1`: Missing required API key (e.g. `GEMINI_API_KEY` not set for `summarize --flash`) or runtime error.
- Always verify ingestion/search results via `status` (`total_documents`, `total_chunks`) or `GET /api/status` readback rather than assuming success from exit code alone.

## Related Documentation

- User documentation: [`README.md`](README.md) · [`README_de.md`](README_de.md)
- Machine-readable index: [`llms.txt`](llms.txt) · [`llm.txt`](llm.txt)
- Architecture & schema: [`ARCHITECTURE.md`](ARCHITECTURE.md)
- Security boundaries: [`SECURITY.md`](SECURITY.md)
