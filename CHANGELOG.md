# Changelog

All notable changes to **Agent Toolbox** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- **3 new entries** (catalog: **224 → 227 tools**), each linked to its Korean deep-dive post:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +1):** `MADR` — Markdown template standard for Architectural Decision Records (ADRs).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +2):** `FlashAttention` — IO-aware exact-attention GPU kernels; `DeepSeek-V3` — open-weight MoE model using Multi-Head Latent Attention (MLA).
- **GitHub popularity data:**
  - New `scripts/update_stars.py` reads every entry with a `github.com` URL, fetches `stargazers_count` via `gh api`, appends a dated snapshot to the new `data/stars_history.json`, and writes `stars` / `stars_week_delta` (against the newest snapshot at least 7 days old; `null` until a week of history exists) plus `meta.stars_updated_at` into `data/tools.json`. Renamed repos follow the API redirect; missing or private repos are reported and skipped without failing the run.
  - First snapshot (2026-12-06): 196 repos updated, 6 repos not found (HTTP 404).
  - `scripts/build_docs.py` validates and carries the new fields, adds a **⭐ Stars** column to the category READMEs, and shows the star date in `README.md` / `README.ko.md`.
  - The search web app (`docs/index.html`) gains **Sort: Popular (stars)** and **Sort: Rising this week** (also via `?sort=popular|rising`), plus a star count and weekly gain on each card.

### Changed
- Regenerated all bilingual READMEs and synced `docs/tools.json`.

---

## [1.0.1] - 2026-12-06

### Added
- **23 new tools, models, and skills** across 6 categories (total catalog: **201 → 224 tools**):
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +6):**
    - `LoopForge` (Tencent) — Multi-agent team delegation workspace
    - `AG-UI` — Open standard protocol connecting AI agents to web/app frontends (complements MCP & A2A)
    - `Gortex` — Go-based Tree-sitter (257 languages) local code knowledge graph MCP engine
    - `fast-anything` — Targeted Rust conversion tool for performance bottlenecks
    - `rust-anything` — Incremental Rust migration CLI & skill with automated behavioral parity checks
    - `AppStoreCompliance` — Pre-submission Apple App Store & Google Play rejection checker and playbook
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +2):**
    - `Univer` — Open-source embeddable web spreadsheet, document, and slide editor library
    - `Ghost Downloader 3` — Cross-platform multi-threaded download manager (HTTP, BitTorrent/Magnet, M3U8/DASH)
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +10):**
    - `ffmpeg-skill` — Local FFmpeg agent skill & MCP server (42 video tools, no cloud/API keys)
    - `video-shotcraft` — Product promo video skill for Claude Code & Codex (150+ Remotion shot recipes)
    - `DriveBlox` — Driving video diffusion model with code-defined blocks worlds and instance-level memory
    - `VoltAgent/awesome-design-md` — Curated design systems documented as agent-readable `DESIGN.md` files
    - `Gemini 4 Live & Live Translate` — Google's ultra-low-latency live voice/video and 70+ language real-time translation models
    - `ByteDance Seed TTS 3.0` — Expressive TTS model with 80+ inline audio delivery tags
    - `Baidu Unlimited-SVG` — Open-source raster-to-SVG vector reconstruction model
    - `ArtReveal` — Articulated 3D furniture generator with interactive doors and drawers
    - `SAFE-Hair` — Strand-level 3D hair reconstruction model from portrait photos
    - `GaussianDiT` — Whole-room 3D scene generator combining Gaussian Splatting and Diffusion Transformers
  - **🎮 Game Dev & Assets (`04-game-dev`, +1):**
    - `Quixel Megascans (Fab)` — ~23,000 photorealistic 3D scans, surfaces, and foliage free on Fab
  - **📚 Education, Learning & Research (`05-education-and-research`, +1):**
    - `MiniMind` — Pure-PyTorch educational project for training tiny LLMs from scratch (pretrain, SFT, DPO, RL)
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +3):**
    - `ggml` — Foundational C/C++ tensor and quantization library powering `llama.cpp`
    - `Magpie (yetone/magpie)` — Local AI subscription pooling gateway with automatic quota fallback
    - `SubQ Savant` — Ultra-long-context AI model supporting up to 4 million tokens in a single pass
- **New Claude Code Guide #5 (`08-claude-code-guides`):**
  - Added bilingual guide [05-opus-5-5-prompting-12-commandments.md](08-claude-code-guides/05-opus-5-5-prompting-12-commandments.md) / [05-opus-5-5-prompting-12-commandments.ko.md](08-claude-code-guides/05-opus-5-5-prompting-12-commandments.ko.md) covering Anthropic's 12 Commandments for Opus 5.5 prompting and a drop-in `CLAUDE.md` / `AGENTS.md` template.
- **Versioning & Changelog Support:**
  - Added `meta.version` (`1.0.1`) to `data/tools.json`, version badge + `CHANGELOG.md` link in generated root READMEs (`scripts/build_docs.py`), and version display in the GitHub Pages search UI (`docs/index.html`).

### Changed
- Enriched `plannotator` description (EN/KO) to highlight its unified multi-agent Inbox for questions and review requests.
- Updated Guide #4 navigation footer to link forward to Guide #5.
- Regenerated all bilingual READMEs (`README.md`, `README.ko.md`, categories `01`–`08`) and synced `docs/tools.json` & `docs/guides.json` (`updated_at: 2026-12-06`).

---

## [1.0.0] - 2026-11-29

### Added
- Initial curated **Agent Toolbox** catalog with **201 tools** organized into 7 domain categories (`01-coding-and-dev` through `07-security-and-osint`).
- Bilingual documentation (`README.md` English default + `README.ko.md` Korean with language switcher) generated from `data/tools.json` via `scripts/build_docs.py`.
- `08-claude-code-guides` category with 4 bilingual Claude Code usage guides (Nov 2026 official docs best practices, permissions/security setup, verification & prompt patterns, Projects Beta & workspace features).
- Interactive GitHub Pages web apps for tool search (`docs/index.html`) and guide reading (`docs/guides.html`).
