# Changelog

## [Unreleased]

- **Discoverability, Policy P-022, GUI Screenshot & Data-Gate Hardening (Pfad B, 2026-12-06)**:
  - **Policy P-022 Artifacts**: Added `SKILL.md`, `llm.txt`, updated `llms.txt` (`Last-checked: 2026-12-06`), and added `"Product Skill"` URL in `pyproject.toml` (version `0.4.0` strictly frozen per T-20260920-167562623).
  - **Visual Previews**: Added real offscreen PySide6 3-panel screenshot (`assets/gui-preview.png`) and dark CLI workflow vector preview (`assets/terminal-workflow.svg`) while preserving existing header banners (`assets/banner.png`, `assets/banner.svg`).
  - **CLI & Web-Viewer Accuracy**: Corrected documented CLI examples (`ingest`, `search-all`, `status`, `queue`, `summarize`) and Web-Viewer routes (`/summaries`, `/folders`, `/doc/<id>`) in `README.md` and `README_de.md`; updated `sqlite-transit-sync` link to `open201miles/sqlite-transit-sync` and added Geiger AI attribution note in Section 18.
  - **Data-Gate, Pytest CWD Isolation & Community Health**: Untracked `MARKETING-LOG.txt` and `scripts/_private/patch_webviewer.py`, neutralized host-scoped example strings in `transit.py` and historical `CHANGELOG.md` entry, anchored `basetemp` in root `conftest.py` (`T-20261114-932985855`), updated `SECURITY.md` with private email contacts (`PVR=false`), added `.github/ISSUE_TEMPLATE/{bug_report,feature_request}.md`, and expanded contract tests in `tests/test_metadata.py` (219 core tests passing).

- **Discoverability, Visual Architecture & Desktop/Web UI Workflows (Pfad B, 2026-11-04)**:
  - **Verified Badges Synchronization**: Added live CI workflow status badge and verified test count badge (219 passed) to both English `README.md` and German `README_de.md`.
  - **Desktop GUI 3-Panel Wireframe & Architecture**: Added comprehensive ASCII layout architecture for the 3-panel PySide6 interface (Directories, Documents, Preview) across both READMEs.
  - **Web Viewer Endpoint Topology & Sequence Diagram**: Documented the stdlib HTTP server routes (`/`, `/search`, `/browse`, `/document/<id>`, `/api/status`) and integrated a sequence diagram demonstrating query sanitization, BM25 matching, and HTML generation.
  - **Contract Tests & Parity**: Ensured strict compliance with 18-point dual-anchor navigation parity (`<a id="sec-01"></a>` to `<a id="sec-18"></a>`), banner asset guardrail (`test_banner_and_asset_guardrail`), Mermaid syntax verification (`lint_mermaid.py`), version freeze at 0.4.0 (T-20260920-167562623), and 0 whitespace errors.

- **Test Environment & Import Fallback Hygiene (Pfad A, 2026-11-01)**:
  - **Pytest Conftest Setup**: Added 	ests/conftest.py ensuring repo root is inserted into sys.path and providing fallback KnowledgeDigest module alias during direct test runs without prior pip install -e ..
  - **Graceful Import Fallback in 	est_transit.py**: Added 	ry...except ImportError fallback for KnowledgeDigest.schema and KnowledgeDigest.transit imports, ensuring standalone execution parity with 	est_core.py and 	est_bach_import.py.
  - **Test Suite Verification**: Verified all 219 tests pass (1 skipped for optional sqlite-transit-sync),
uff check reports 0 errors, compileall clean, and all contract tests green. Version 0.4.0 strictly unchanged (T-20260920-167562623).


- **Documentation and package boundary corrections (2026-10-12)**: Clarified that core indexing/search use the local database while optional provider and synchronization paths may transfer configured data; corrected CLI/configuration documentation; bounded dependency/license and security statements; added a wheel/sdist smoke gate for the packaged GUI icon. Version remains 0.4.0.

- **Bugfix-Sweep (2026-10-06)**:
  - **FTS5-Delete-Trigger repariert (Schema v5)**: Die Trigger nutzten den FTS5-`'delete'`-Befehl auf regulären FTS5-Tabellen → `SQL logic error` bei jedem Löschen von Chunks (Re-Ingest, `index --force`, Web-Viewer-Löschen, `deduplicate`). Bestehende Datenbanken werden beim Öffnen migriert.
  - **Löschen konsistent**: Web-Viewer und `deduplicate` entfernen zuerst die DB-Einträge (Transaktion) und verschieben danach die Datei in `_Papierkorb`; Fehler pro Eintrag brechen den Lauf nicht mehr ab.
  - **GUI**: Falsche relative Imports (`..schema`/`..config`) ließen die Dokumentliste immer leer; nach dem Sortieren wurde das falsche Dokument geöffnet; Scan-Threads nutzten eine im GUI-Thread erzeugte SQLite-Connection (jede Datei schlug fehl); EventBus-Handler liefen in Worker-Threads (jetzt Queued-Dispatch in den GUI-Thread).
  - **Summarizer**: Fehlgeschlagene Chunks führen zu Status `error` statt `done`; verwaiste `processing`-Einträge (> 30 min) werden zurückgesetzt, Ctrl+C setzt das aktuelle Item auf `pending`; Kostenschätzung auf claude-haiku-4-5-Preise ($1/$5 pro MTok) aktualisiert.
  - **Suche**: FTS5-Syntaxfehler (z.B. `COVID-19`, `E-Mail`, `c++`) werden mit quotierten Tokens wiederholt, danach LIKE-Fallback (auch für Dokumente); `%`/`_` werden in LIKE-Fallbacks und Verzeichnisfiltern escaped; Verzeichnisfilter matchen keine Geschwister-Ordner mehr (`docs` ≠ `docs2`).
  - **Ingest**: Re-Ingest setzt Zusammenfassungen und Queue-Status zurück; archivierte Dokumente werden über `archived_path` gefunden; UTF-8-BOM wird entfernt (Frontmatter-Erkennung); der Chunker erzwingt die Obergrenze von 500 Wörtern auch bei Text ohne Satzgrenzen.
  - **Sonstiges**: `is_active = 0` bleibt beim Skill-Index erhalten; Operator-Präzedenz bei `content_hash` korrigiert; `Config` teilt Default-Listen nicht mehr zwischen Instanzen; `zoll_station.py` ruft die CLI als Modul auf; plattformübergreifendes Öffnen von Dateien (Windows/macOS/Linux).
  - **Transit-Sync optional**: `sqlite-transit-sync` ist nicht auf PyPI – Import ist jetzt optional, die Sync-Tests werden ohne Paket übersprungen statt die gesamte Test-Collection abzubrechen.
  - **Tests**: 43 neue Regressionstests (`tests/test_bugfixes_2026_10.py`) plus Lifecycle-Tests in `tests/test_transit.py`.

- **Discoverability, Visual Architecture & Level 1 SBOM (Pfad B, 2026-09-22)**:
  - **18-Point Bilingual Navigation Parity**: Implemented 18-point dual-anchor navigation parity (`<a id="sec-01"></a>`...`<a id="sec-18"></a>`) across `README.md` and `README_de.md` with reciprocal dual anchors for backward compatibility.
  - **Target Personas & SEO Discovery**: Added explicit persona profiles (`[PERSONA-01]` to `[PERSONA-04]`) with high-intent search queries for AI engineers, researchers, compliance officers, and automation builders.
  - **Comprehensive 10-Dimension Comparison Matrix**: Integrated comparison matrix benchmarking KnowledgeDigest against cloud SaaS (Notion AI, Glean), heavy vector databases (Pinecone, Chroma), desktop search (Everything, Spotlight), and ad-hoc scripts.
  - **Level 1 SBOM & Governance Invariants**: Created canonical `NOTICE` attribution and `THIRD_PARTY_LICENSES.md` documenting direct dependencies, 10 runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`), and unprivileged user mode (`RunAsInvoker`).
  - **Zero-Copyleft Isolation Guarantee**: Reaffirmed Decision E08 isolating distribution from AGPL copyleft through `pypdfium2` (Apache-2.0 / BSD-3-Clause) and dynamically linked PySide6 (LGPL-3.0).
  - **Statutory Disclaimer & Security SLA**: Embedded German statutory gift disclaimer (§ 521 BGB Gefälligkeitsrecht) and 48-hour initial response SLA into Section 18 of both documentation files.
  - **GitHub Topics & Metadata**: Saturated 20/20 topics on GitHub and synced 20 keywords in `pyproject.toml`. Expanded `[project.urls]` with Notice, Third-Party Licenses, Marketing Log, LLM Ready, and Bug Tracker.
  - **Windows Pytest Hardening**: Configured `addopts = "-ra -q --basetemp=.pytest_tmp"` in `pyproject.toml` to prevent Windows symlink temp file collisions (`[WinError 5]`), and updated `.gitignore` for multi-host and lock defense.
  - **Contract Test Suite Expansion**: Added comprehensive metadata contract tests in `tests/test_metadata.py` verifying NOTICE, Level 1 SBOM, 18-point bilingual navigation, version freeze at `0.4.0` (T-20260920-167562623), and § 521 BGB / 48h SLA clauses.

## 2026-09-14

- **Repository Hygiene & Critical Scoping Fix (Pfad A)**:
  - Fixed `F823 UnboundLocalError` on `Path` in `digest.py` caused by inner import shadowing module-level variable in CLI `dups` command.
  - Resolved 24 code and import warnings across `digest.py`, `web_viewer.py`, `chunker.py`, `gemini_flash_summarizer.py`, `summarizer.py`, `launcher.py`, `gui/app.py`, `gui/main_window.py`, `gui/panels/document_list.py`, `gui/widgets/search_bar.py`, and test suites. `ruff check .` now passes with 0 issues.
- **Packaging & PEP 621 Standardization**:
  - Upgraded `pyproject.toml` with PEP 621 compliant metadata, `license = { text = "MIT" }`, Python 3.13 and OS classifiers.
  - Added grouped optional dependencies (`extract`, `gui`, `llm`, `test`, `all`).
  - Expanded `[project.urls]` with canonical links to Documentation, Architecture, Changelog, Security Policy, Parent Organization (`file-bricks`), and Umbrella Ecosystem (`open-bricks`).
  - Configured pytest default options (`addopts = "-ra -v"`).
- **CI Matrix Hardening (`.github/workflows/tests.yml`)**:
  - Replaced invalid action versions with official `actions/checkout@v4` and `actions/setup-python@v5`.
  - Added workflow-level `concurrency` with `cancel-in-progress: true` to prevent duplicate CI runs.
  - Added 15-minute job timeout and expanded Python test matrix to `["3.10", "3.11", "3.12", "3.13"]`.
- **Git & Multi-Host Sync Hygiene**:
  - Added `.gitignore` patterns for multi-host conflict artifacts (`*-<HOST>*`, `*.sync-conflict-*`, `*.conflict`) and testing/linting caches (`.pytest_cache/`, `.ruff_cache/`, `.coverage`).
- **Security Policy Hardening**:
  - Updated `SECURITY.md` with supported versions table (0.4.x active support), response SLAs (48h acknowledgement, 5 business days triage), and local-first zero-egress invariants.
- **Contract Test Suite Expansion**:
  - Added `tests/test_metadata.py` with 8 automated contract tests covering PEP 621 structure, version parity, manifest integrity, bytecode compilation across all files, security policy clauses, CI workflow guardrails, and banner preservation (`HOOK-BANNER-ASSET-01`). Total test suite expanded to 148 passed tests.
- **Documentation & Badges**:
  - Synchronized test badges in `README.md` and `README_de.md` to 148 passed.
  - Refreshed `llms.txt` timestamp to 2026-09-14.

- Discoverability, Design & Architecture Enhancement (Path B).
- Updated test badges to 130 passed tests, added PySide6 and Architecture badges.
- Added comprehensive Ingestion & Retrieval Lifecycle Sequence Diagram (`mermaid`) to `README.md`, `README_de.md`, and `ARCHITECTURE.md`.
- Completed and enriched `## What It Does` section in `README.md` with detailed capabilities and value proposition.
- Validated all Mermaid diagrams with `lint_mermaid.py` (0 syntax issues).
- Synchronized `llms.txt` timestamp and architecture references.

## 2026-07-26

- Discoverability, SEO & README Design Audit (Path B).
- `README.md` & `README_de.md`: integrated Shields.io badges (Pytest 92 passed, Local-First, LLM-Ready), GFM LLM note callout (`> [!NOTE]`), and Mermaid system architecture diagram.
- `pyproject.toml`: added `[tool.pytest.ini_options]` with `pythonpath = "."` and `testpaths = ["tests"]`.
- `llms.txt`: updated `Last-checked` timestamp to `2026-07-26`.

## 2026-07-25

- Technical hygiene audit: verified Pytest test suite (92/92 passed cleanly).
- `llms.txt`: updated `Last-checked` timestamp to 2026-07-25.
- `.gitignore`: added patterns for host-specific local README copies (`README-*Studio.md`).

### Security
- Web viewer: state-changing routes (`/open/`, `/api/reset_doc/`, `/api/delete_file/`) are now POST-only (405 on GET — previously a simple `<img src>` GET could delete files), with a Host-header gate against DNS rebinding and an Origin/Referer gate against CSRF (empty Origin stays allowed so local CLI tools like curl keep working). Regression tests in `tests/test_web_viewer_security.py`.
- Web viewer: FTS5 search snippets are now HTML-escaped before `<mark>` highlighting is re-inserted (stored XSS via indexed document content).

### Changed
- Config discovery now honors `$XDG_CONFIG_HOME`/`~/.config/knowledgedigest/` on Linux/macOS (as the README already promised) and skips an empty `%APPDATA%`.
- The `summarize_model` config key is now passed through to the summarizer (was previously ignored).
- Server-specific deployment scripts removed from the public repository (kept privately).
- `llms.txt`: added `## Last-checked: 2026-06-11`, `## Audience` (5 groups), and `## Search Phrases` fenced code block (9 phrases).
- `README.md`: corrected BACH Integration link (`github.com/lukisch` → `github.com/ellmos-ai/bach`).

### Fixed
- `TODO.md` removed from Git tracking and added to `.gitignore` (contained internal audit paths).

## 2026-06-06

- Updated the test workflow to current `actions/checkout@v6` and `actions/setup-python@v6` majors.

## 2026-06-02

- Added packaging metadata so the repository can be installed as `knowledgedigest` while exposing the `KnowledgeDigest` package.
- Added GitHub Actions test workflow for Python 3.10, 3.11, and 3.12.
- Updated community workflow action versions.
- Corrected repository links from the former `lukisch` location to `file-bricks/knowledgedigest`.
- Aligned public docs with version `0.4.0` and cleaned visible encoding artifacts.

## 2026-05-17

- Added unit tests for core modules.

## 2026-05-01

- Added KnowledgeDigest icon and EXE build support.
- Backported v0.4.0 features from the local knowledge database line, including Gemini Flash summarization, deduplication, trash handling, and agent routing.
