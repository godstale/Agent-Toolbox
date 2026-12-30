# Changelog

All notable changes to **Agent Toolbox** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Fixed
- **Sculta license (2026-12-29):** `Sculta (구 Forma)` now states the MIT license (the repo's `LICENSE` file and the GitHub API report MIT; the entry said GPL-3.0 from the earlier Forma days) and notes the change from GPL-3.0.
- **Moved and archived repos (2026-12-26 catch-up run):** nine entries now point to the repo's current GitHub path after org or repo renames (GitHub redirects confirmed, star counts match): `Hindsight` → `hindsightai/hindsight` (Vectorize renamed itself Hindsight AI), `Andrej Karpathy Skills` → `multica-ai/andrej-karpathy-skills` (description now says it is a third-party single `CLAUDE.md`, not Karpathy's own repo, with no LICENSE file), `Understand-Anything` → `KnowifyLab/Understand-Anything`, `tester-army/e2e` → `e2e-inc/e2e`, `Open Interpreter` → `openinterpreter/openinterpreter`, `Google MCP Toolbox` → `googleapis/mcp-toolbox`, `OpenMontage` → `OpenMontageInc/OpenMontage`, `ACE-Step` → `ACE-Music/ACE-Step`, `NVIDIA OpenShell` → `ai-openshell/openshell`. The old paths are recorded under `renames` in `data/stars_history.json` so week deltas follow. `GSD` (archived 2026-05-31) and `NotebookLM Skill` (archived 2026-09-10) now say they are archived. `Sculta`, `ECC` and `Daytona` were already correct (renamed, renamed, archived) and needed no change; `PR-Agent` and `MCP for Blender` had no entry yet and were added under their new paths.
- **Licenses and links (2026-12-26, run 2026-12-20):** `context-mode` now states the Elastic License 2.0 (source-available, not OSI open source; the API reports `NOASSERTION`), describes the local sandbox and SQLite FTS5 index, and links the Korean deep dive; `T3 Code` (`t3code`) now lists the chat UI, Visual Replies, Guest Links, T3 Connect, MIT license with separate trademark limits, and links its deep dive; `Paseo` now notes that third-party components are excluded from its Apache-2.0 license. `chrome-devtools-mcp` was already BSD-3-Clause.
- **Status and numbers refreshed (2026-12-19):** `Heretic` now states that `p-e-w/heretic` is archived and read-only (AGPL-3.0, no more updates); `plinkfx` now lists 303 sound effects (was 274, README as of 2026-12-19); `Colibri` description now says hot experts stay on the GPU while cold ones spill to RAM and NVMe SSD. `Real-ESRGAN` was already marked as paused since August 2024 (last push 2024-08-06) and needed no change.
- **Moved GitHub repos (2026-12-07):** `Ponytail` → `https://github.com/DietrichGebert/ponytail` and `HyperFrames` → `https://github.com/heygen-com/hyperframes` (old URLs returned 404); star counts refreshed (5 other 404 entries left unchanged).
- **Juice-1 link (2026-12-10):** `juice-1.com` no longer resolves; the entry now points to the official `https://tryjuice.ai/` and links the new Korean deep dive.
- **chrome-devtools-mcp license (2026-12-18):** description now states the BSD-3-Clause license (an earlier deep dive listed Apache-2.0). AFFiNE (mixed license) and AutoClip (`zhouxiaoka/autoclip`) were already correct.

### Added
- **Star refresh (2026-12-30):** 355 entries (354 of 355 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 258 entries against the 2026-12-22 snapshot; entries added since then and non-GitHub or org-page entries stay empty. The README star date is `2026-12-30`.
- **Trends (2026-12-30):** added a bullet on the three checks to run before switching on an agent tool (access scope, data egress, license and cost: Anthropic srt, NVIDIA NOCA, Anarlog, MLflow, Deep-Live-Cam; EN and KO) linking the Korean GitHub weekly trending deep dive, and dropped the stalest bullet (low-bit quantization for a 35B MoE); the `scripts/add_en_translations.py` trend table is synced.
- **4 new entries** (catalog: **423 → 427 tools**, 2026-12-30 update), each linked to the Korean deep-dive post (`?p=1268`) and checked against its GitHub repo (stars, license, archive status): `Horizon` (`Thysrael/Horizon`, MIT, AI news radar, in `02-productivity-and-business`), `Deep-Live-Cam` (`hacksider/Deep-Live-Cam`, AGPL-3.0 code with a non-commercial core model; the description states the consent and deepfake-label rule, in `03-media-and-creative`), `MLflow` (`mlflow/mlflow`, Apache-2.0, telemetry on by default, in `01-coding-and-dev`) and `Anthropic sandbox-runtime (srt)` (`anthropics/sandbox-runtime`, Apache-2.0 beta; reads are allowed by default, in `06-local-ai-and-infra`). Skipped as already listed (matched by URL): `NVIDIA NOCA`, `Reverse API Engineer`, `Agent Sprite Forge`, `Cinetic` (as `Cinetic Studio`), `Google GNM`, `ui-ux-pro-max-skill` (as `UI/UX Pro Max`), `anarlog` and `MinerU 2.5` (as `MinerU`). Existing entries were left unchanged.
- **Star refresh (2026-12-29):** 351 entries (350 of 351 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 258 entries against the 2026-12-22 snapshot. The README star date is `2026-12-29`.
- **No new entries (2026-12-29 update):** of the 5 candidates, `Sculta (구 Forma)`, `OpenGame`, `PixelCore` and `Claude Code` (`anthropics/claude-code`) were already listed, and `Claude Desktop` was skipped (a closed-source desktop app that is the subject of a news story, not an open catalog tool). No trend change: tonight's reports are one news incident and a recap of tools already covered by the 2026-12-28 MCP-bridges trend.
- **19 new entries** (catalog: **404 → 423 tools**, 2026-12-28 update), each linked to its Korean deep-dive post and checked against its GitHub repo or official page: 9 coding and dev (`Pi`, `OpenClaw`, `Mobile Dive`, `Reverse API Engineer`, `Obscura`, `300 Free Resource Websites`, `Agentic Awesome Skills`, `Cost X-Ray`, `Blood`), 1 productivity (`Agent Memory`), 7 media (`RhinoMCP`, `Higgsfield MCP` linked to its official MCP page, `NVIDIA Audio2Face-3D`, `transitions.dev`, `Open UI (21ar)`, `Google DemoLab`, `NVIDIA NanoCode2Video (Nanolize)`), 1 game dev (`Unreal Engine Skills for Claude Code`) and 1 research (`prompts.chat`). Licenses are stated as the repo reports them; `transitions.dev`, `Open UI`, `300 Free Resource Websites` and `prompts.chat` have no standard license file, which the descriptions say. Skipped, with reasons: 16 candidates already listed (15 matched by URL: Claude Code Game Studios, MCP for Blender, ACE-Step 1.5, OpenCode, Superpowers, Matt Pocock Skills, MarkItDown, Firecrawl, Agent Browser, REA, Google GNM, OpenCodeReview, UI/UX Pro Max, Agent Sprite Forge, Vibe Trading; plus `Claude Code`, already listed as `anthropics/claude-code`); `Claude Opus 5.6` (only the generic anthropic.com home page is cited, no model page) and `VWorld` (a government data platform used in one workflow step, not an AI tool).
- **Star refresh (2026-12-28):** 351 entries (350 of 351 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 251 entries against the 2026-12-19 snapshot (renamed repos follow `renames`); the 18 new GitHub entries have stars but no delta until a week of history exists, and 72 entries (non-GitHub pages or org pages) have no star count. The README star date is `2026-12-28`.
- **Trends (2026-12-28):** added an MCP-bridges bullet for 3D, CAD and game engines (Epic's official Unreal plugin, Blender MCP, RhinoMCP; EN and KO) linking the Korean game studio deep dive, and dropped the stalest bullet (agent cloud sandboxes); `scripts/add_en_translations.py` trend table synced.
- **95 new entries** (catalog: **309 → 404 tools**, 2026-12-26 catch-up run of 32 reports from 52 videos): 22 coding and dev (Context7, gstack, Caveman, PR-Agent, FreeHand, claw-code, Gemini Skills, OpenAI Plugins, Freefall, DeskDive, NVIDIA NOCA, Gemini Computer Use for Mac, OpenAI Skydive and more), 3 productivity (anarlog, Yogurt, Rusty Teams), 14 media (Cinetic, MiniMax-H3 builds, Lyria 4, Meta Muse Realtime Voice, ACE-Step 1.5, MCP for Blender, Google GNM and more), 32 game dev (Unity MCP, Godot AI, Aseprite MCP servers, Pixelorama, pixel and VFX tools), 3 research (Rattle, OpenAI Math Repository, lm_understand-logs) and 21 local AI and infra (Gemini Helium, GPT-6.3 Astra, Inkling 2 Mini, GLM-5.4, Muse Glimmer 1.5 30B, MemT-1.0 repo and weights, Splash, Cloudflare Sandbox SDK and more). Each links its Korean deep dive. Skipped, with reasons: `DSH Desktop` (two community repos matched only by feature to the existing DeepSeek Harness entry), `openpilot` and `MuJoCo` (driving and robotics, no matching category), `MIT + NO CLAUDE License` (license text, not a tool), `Claude Conjectures` (hypothesis catalog and grant program), `Gemini Titanium` (restricted access, no public way to use it), `AlphaFold Kinome` (blog and paper only), `Cohere North Code` (enterprise product page), `Microsoft MAI Transcribe 2.5` (only a homepage, no model page), `Talos Engine` (invite-only beta), `Kenney Particle Pack` (covered by Kenney Assets). About 80 other candidates were already listed.
- **Star refresh (2026-12-26, re-run for the new entries):** 333 entries (332 of 333 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 251 entries against the 2026-12-19 snapshot (renamed repos follow `renames`); the 74 new GitHub entries and 8 entries added after that snapshot stay empty until a week of history exists, and 71 non-GitHub entries have no star count.
- **Trends (2026-12-26):** added a looped-transformer open-weights bullet (Inkling 2 Mini, Sabi Noema 1.5, GLM-5.4) and a computer-use agent bullet (Gemini for Mac and Skydive vs Freefall, DeskDive and NVIDIA NOCA; EN and KO), and dropped the two stalest bullets (agent workspace apps, Claude Code mods).
- **1 new entry** (catalog: **308 → 309 tools**, 2026-12-26 update, run 2026-12-20): `Herdr` (`herdrdev/herdr`) — Rust agent-native terminal runtime and multiplexer (Apache-2.0), in `01-coding-and-dev`, linked to the Korean workspace-apps deep dive. Skipped as already listed: Decepticon, pixelcore, Agent Sprite Forge, PixelFX, asd-ste100-skill, Orca, Paseo, Paseo Hub, T3 Code, Qwen4-35B-A3B GSQ-RCO GGUF, GSQ, RCO, ICM Architect, OpenCLI, Unsloth, LangBot, Context Mode. Not added: the Herdr sub-repos `herdr-app` and `herdr-core`.
- **Star refresh (2026-12-26):** 259 entries (258 of 259 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 251 entries against the 2026-12-19 snapshot; new entries and non-GitHub entries stay empty. The README star date is `2026-12-26`.
- **Trends (2026-12-26):** added a low-bit quantization bullet (Qwen4-35B-A3B in 3.25-bit GGUF on 16 GB VRAM via GSQ and RCO; EN and KO) linking the Korean deep dive, and dropped the stalest bullet (local inference engines for Qwen4); `scripts/add_en_translations.py` trend table synced.
- **12 new entries** (catalog: **296 → 308 tools**, 2026-12-22 update), each linked to its Korean deep-dive post and checked against its GitHub repo or official site:
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +1):** `Flectar Mail` — pure-Rust lightweight mail app (AGPL-3.0, beta).
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +2):** `ACE Music v1 Flash` — open-weight local music model (Apache-2.0); `Vidu S3` — real-time Avatar and Editing video models (community model license).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +9):** agent cloud sandboxes `Daytona` (its open-source repo is unmaintained since June 2026), `E2B`, `Modal`, `Cloudflare Containers & Sandbox SDK`, `Vercel Sandbox`, `Amazon Bedrock AgentCore`; plus `MFlashKV` (GPU-initiated NVMe KV-cache I/O, MIT), `MiniMax M4` (technical report out, weights not released yet) and `Locally Uncensored` (local AI studio, AGPL-3.0).
  - Skipped as already listed: Browser Use, Context Mode, Hindsight (same repo as `vectorize-io/hindsight`), LangBot, WorldMonitor, ICM Architect, Magnitude, Decepticon, Orca, Hermes Agent, Superpowers, T3 Code, Claude-Mem, OpenMausBot, Claude Code Game Studios, Impeccable, Hallmark, Awesome Design MD, Stitch Skills, AutoClip, Sculta, Scrapling, last30days-skill, CLI-Anything, AFFiNE. Skipped as unconfirmable (only a generic vendor home page, no model page or repo of their own): `OpenAI GPT-6.3 Astra`, `Claude Duet`, `Google Gemini Transcribe 1`, `Microsoft MAI-Transcribe-2.5`, `Alibaba HappyWan`.
- **Star refresh (2026-12-22):** 258 entries (257 of 258 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 235 entries against the 2026-12-11 snapshot; the rest are new, org pages, or not on GitHub. The README star date and the web app's Popular and Rising sorts read the refreshed fields.
- **Trends (2026-12-22):** added an agent cloud sandbox bullet (Daytona, E2B, Modal, Cloudflare, Vercel, AWS AgentCore; EN and KO) linking the comparison guide, and dropped the stalest bullet (open-source game dev and sprite pipelines).
- **1 new entry** (catalog: **295 → 296 tools**, 2026-12-19 update), linked to the Korean GitHub weekly trending post and checked against its GitHub repo:
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +1):** `Bitcoin Core` — reference Bitcoin full node (MIT); not an AI project, listed because it trended and shipped the CVE-2026-117348 fix in v30.5 / v31.3 / v32.1.
  - Skipped as already listed: Strata, Colibri, oMLX, Magnitude, Basalt, Project Maya, DwarfStar (ds4), TensorFold, Unsloth, Orca, CrossDesk, Infisical, Laravel for Rust, last30days-skill, OpenWorker, formal-math, awesome-design-md, Gemini Nano Banana 3 (already covered), OpenAI Codex Capture Plugin, UI Pattern Atlas, Juice-1, pixelfx. Skipped as unconfirmable: `ChatGPT Images 2.6 (GPT-Image-2.6)` (only the generic openai.com home page is cited, no model page).
- **Star refresh (2026-12-19):** 251 entries (250 of 251 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 235 entries against the 2026-12-11 snapshot; the rest are new, org pages, or not on GitHub. The README star date and the web app's Popular and Rising sorts read the refreshed fields.
- **Trends (2026-12-19):** no change; the local inference engine bullet already covers GPU, RAM, and SSD tiered offloading.
- **6 new entries** (catalog: **280 → 286 tools**, 2026-12-18 second pass), each linked to its Korean deep-dive post and checked against its GitHub repo, Hugging Face page or site:
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +1):** `Knowledge Wiki (Anthropic Quickstart)` — markdown knowledge wiki reference notebook for Managed Agents (MIT).
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +2):** `Gestalt` — design orchestration service that directs coding and asset models (sign-up required); `Handy` — offline open-source dictation app (MIT, listed by its GitHub repo; site handy.computer).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +3):** `Unsloth Qwen4-35B-A3B GGUF`, `loopedqwen` (Looped Qwen4 code and benchmark repo), and `Amazon Ergo` (1.1T MoE open weights, custom license).
  - Skipped: `MiniMax M4` (no official open weights or model page yet), and the already listed Qwen4-35B-A3B, Qwen4 EXL3 16GB, Cohere Transcribe 2 and Nano, OpenUI, Juice-1, OpenWorker, QM, AFFiNE, Stitch Skills, diagram-design, awesome-design-md, last30days-skill, AutoClip, Heretic, formal-math, Claude Code.
- **Star refresh (2026-12-18, second run):** 243 entries (242 of 243 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404, previous value kept). `stars_week_delta` is filled for 235 entries against the 2026-12-11 snapshot (the newest one at least 7 days old); the rest are new this week, org pages, or not on GitHub. Entries pointing to a sub-folder of a repo show that repo's stars.
- **9 new entries** (catalog: **286 → 295 tools**, 2026-12-18 third update), each linked to its Korean deep-dive post and checked against its GitHub repo, Hugging Face page, or project page:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +3):** `better-claude` and `claude-code-mods (hamzafer)` — Claude Code mod and plugin collections; `awesome-claude-code-mods` — directory of 9,500+ Claude Code mods with access info shown before install.
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +3):** `Pocket City` — skill that builds offline 3D hand-drawn mini maps from OpenStreetMap data; `MiniMax H3` — open-weight multimodal video model; `FreeVideo` — runs MiniMax H3 locally from 8 GB VRAM.
  - **📚 Education, Research & Learning (`05-education-and-research`, +1):** `Game-Anything` — skill that turns a concept into an interactive browser game.
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +2):** `Amperite` (Basalt port to NVIDIA Ampere / RTX 30) and `Basalt-Ada` (community fork for Ada / RTX 40).
  - Skipped as already listed: Basalt, agent-desktop, text-to-cad (now linked to its new deep dive), DeepSeek Harness and DSH Desktop (one combined entry), Matt Pocock Skills, Archify, diagram-design, Ponytail, WaterMarks-Remover, MoneyPrinterTurbo, OmniRoute.
- **Star refresh (2026-12-18, third run):** 249 entries (249 of 250 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404); `stars_week_delta` filled against the 2026-12-11 snapshot and the day's snapshot replaced.
- **Trends (2026-12-18, third run):** added a Claude Code mods ecosystem bullet, refreshed the local inference engine bullet with Amperite and Basalt-Ada (RTX 30 / 40), linked the new deep dives (EN and KO), and dropped the stalest bullet (generative UI).
- **8 new entries** (catalog: **272 → 280 tools**, 2026-12-18 update), each linked to its Korean deep-dive post and checked against its GitHub repo or Hugging Face page:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +1):** `Paseo Hub` — self-hosted automation control plane for Paseo daemons.
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +2):** `LangBot` — messenger bot platform for AI agents (Discord, Slack, LINE, Telegram, WeChat); `Claude Explore` — Claude beta page for cloning and remixing public or org artifacts.
  - **🎮 Game Dev & Assets (`04-game-dev`, +1):** `pixelcore` — WebGL2 code-only pixel art and HTML game skill.
  - **📚 Education, Research & Learning (`05-education-and-research`, +1):** `asd-ste100-skill` — Simplified Technical English rewriting skill for agent-facing English.
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +3):** `Qwen4-35B-A3B GSQ-RCO GGUF` model repo, plus the `GSQ` and `RCO` quantization tools (both ship runnable code).
  - Skipped as already listed: Decepticon, Context Mode, Agent Sprite Forge, PixelFX, Orca, Paseo, T3 Code.
- **Star refresh (2026-12-18):** 240 entries (240 of 241 repos) updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404). `stars_week_delta` is now filled for 234 entries against the 2026-12-11 snapshot.
- **Trends (2026-12-18):** added a coding-agent workspace apps bullet (Orca, Paseo, T3 Code; EN and KO) linking the comparison guide, refreshed the game dev bullet with pixelcore, and dropped the stalest bullet (token-saving layers).
- **8 new entries** (catalog: **264 → 272 tools**, 2026-12-11 update), each linked to its Korean deep-dive post and checked against its GitHub repo:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +3):** `ICM Architect` — folder-and-Markdown agent workflow skill; `OpenCLI` — turns websites into CLI commands through your logged-in Chrome; `Laravel for Rust` — early 0.x full-stack Rust web framework.
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +1):** `UI Pattern Atlas` — searchable UI/UX pattern dictionary with React/Tailwind code and an MCP server (listed by its GitHub repo; site ui-pattern-atlas.pages.dev).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +3):** `Project Maya`, `DwarfStar (ds4)`, and `TensorFold` local inference engines.
  - **🛡️ Security, Reverse Engineering & OSINT (`07-security-and-osint`, +1):** `Decepticon` — autonomous red-team agent framework, for authorized testing only.
  - Skipped as already listed: Unsloth, Strata, Colibri, oMLX, Magnitude, Basalt.
- **Star refresh (2026-12-11):** 234 repos updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404). `stars_week_delta` stays empty until a snapshot at least 7 days old exists (earliest: 2026-12-06).
- **Trends (2026-12-11):** refreshed the local inference engine bullet for the Qwen4-week wave and linked the new engine comparison guide (EN and KO).
- **1 new entry** (catalog: **263 → 264 tools**, 2026-12-10 update), linked to its Korean deep-dive post and checked against the OpenAI Help Center:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +1):** `OpenAI Codex Capture Plugin` — screenshots, before-and-after pairs and short demo videos attached to GitHub PRs or GitLab MRs.
- **Star refresh (2026-12-10):** 226 repos updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404). `stars_week_delta` stays empty until a snapshot at least 7 days old exists (the first one is 2026-12-06).
- **3 new entries** (catalog: **224 → 227 tools**), each linked to its Korean deep-dive post:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +1):** `MADR` — Markdown template standard for Architectural Decision Records (ADRs).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +2):** `FlashAttention` — IO-aware exact-attention GPU kernels; `DeepSeek-V3` — open-weight MoE model using Multi-Head Latent Attention (MLA).
- **GitHub popularity data:**
  - New `scripts/update_stars.py` reads every entry with a `github.com` URL, fetches `stargazers_count` via `gh api`, appends a dated snapshot to the new `data/stars_history.json`, and writes `stars` / `stars_week_delta` (against the newest snapshot at least 7 days old; `null` until a week of history exists) plus `meta.stars_updated_at` into `data/tools.json`. Renamed repos follow the API redirect; missing or private repos are reported and skipped without failing the run.
  - First snapshot (2026-12-06): 196 repos updated, 6 repos not found (HTTP 404).
  - `scripts/build_docs.py` validates and carries the new fields, adds a **⭐ Stars** column to the category READMEs, and shows the star date in `README.md` / `README.ko.md`.
  - The search web app (`docs/index.html`) gains **Sort: Popular (stars)** and **Sort: Rising this week** (also via `?sort=popular|rising`), plus a star count and weekly gain on each card.
- **8 more entries** (catalog: **227 → 235 tools**, 2026-12-07 update), each linked to its Korean deep-dive post:
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +3):** `Orca` — open-source multi-agent IDE with worktree isolation and bots; `OpenCode` — vendor-neutral open-source coding agent (build/plan modes); `Vercel Skills CLI` — `npx skills` installer for agent skills.
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +2):** `AI Job Search` — Claude Code + LaTeX local job-search framework; `Headroom` — local compression of tool outputs/logs/RAG chunks before they reach the LLM.
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +2):** `Forma` — pure-Rust headless 3D modeling engine, CLI and MCP server (also the `forma-3d` WASM npm package); `OpenDesign` — local-first open-source collaborative AI design workspace.
  - **🎮 Game Dev & Assets (`04-game-dev`, +1):** `OpenGame` — open-source game studio connecting 22 coding agents to web-game templates, playtesting and trailer MCP tools.
  - Skipped as already listed: Cloudflare Security Audit Skill, Ruflo, Graphify, Agency Agents, ComfyUI (same repo as `comfyanonymous/ComfyUI`, now `Comfy-Org/ComfyUI`), Three.js, and the `forma-3d` npm package (same repo as Forma). `Ponytail` and `HyperFrames` already exist under repo URLs that now return 404 (`alexphelps/ponytail` → likely `DietrichGebert/ponytail`; `heygen/hyperframes` → likely `heygen-com/hyperframes`); the URLs were left untouched pending owner review.
- **Star refresh (2026-12-07):** 203 repos updated, 7 repos not found (HTTP 404). `stars_week_delta` stays empty until a snapshot at least 7 days old exists (the first one is 2026-12-06).
- **13 more entries** (catalog: **235 → 248 tools**, 2026-12-08 update), each linked to its Korean deep-dive post and checked against its primary source (Hugging Face model pages, GitHub repos, official vendor blogs):
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +2):** `OpenUI` — MIT generative UI framework streaming OpenUI Lang to React/Vue/Svelte/mobile/messenger UIs (listed by its GitHub repo `thesysdev/openui`; site openui.com); `OpenUI Agent Skill` — official skill for designing and debugging OpenUI apps with coding agents.
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +5):** `Cohere Transcribe 2` and `Cohere Transcribe 2 Nano` — Apache 2.0 open-weight ASR (14 languages incl. Korean); `Fish Audio S3 Pro` — low-latency TTS for voice agents; `Juice-1` — 27B frontend design model with MCP; `FLUX 3.1 Image` — unified image generation and editing.
  - **📚 Education, Learning & Research (`05-education-and-research`, +3):** `Google DeepMind Formal Papers` — about 27,940 papers formalized in Lean 4; `MedGemma 2` — open-weight healthcare model with EHR tool calling; `CellGemma` — open cell-response prediction model.
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +3):** `Qwen4-35B-A3B` — Apache 2.0 multimodal sparse MoE; `Qwen4-35B-A3B-EXL3-16GB` — 2.67bpw ExLlamaV3 quantization for 16GB GPUs; `Looped-Qwen4-35B-A3B (v2.2)` — Zero-LoRA recurrent-depth adapter.
  - Model, vendor-blog, and Hugging Face entries have no GitHub repo, so they carry no star count.
- **Trends:** added "Generative UI: Agent Answers Rendered as Charts, Forms & Cards" (OpenUI, Juice-1) and dropped the stalest bullet ("Big Tech Releasing Agent-Native Tools Directly") from "Latest AI Agent Trends" (EN and KO).
- **Star refresh (2026-12-08):** 212 repos updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404). `stars_week_delta` stays empty until a snapshot at least 7 days old exists (earliest is 2026-12-06).
- **15 more entries** (catalog: **248 → 263 tools**, 2026-12-09 update), each linked to its Korean deep-dive post and checked against its primary source (GitHub repos via `gh api`, Google official blog):
  - **💻 Coding & Dev Workflows (`01-coding-and-dev`, +4):** `OpenWorker` — Andrew Ng's local-first desktop assistant and Harness SDK (MIT, beta); `QM (Quartermaster)` — Y Combinator's multiplayer team agent harness (MIT); `Claude Code` — v2.1.334 moves the default auto-compact threshold on 1M-context models to about 400K tokens; `Google Anneal` — alpha Rust-to-Lean 4 formal verification for `unsafe` code (Apache-2.0).
  - **⚡ Productivity, Collaboration & Business (`02-productivity-and-business`, +1):** `AFFiNE` — open-source docs and whiteboard knowledge app (core MIT, parts of the server separately licensed).
  - **🎨 Media, Design & Creative (`03-media-and-creative`, +3):** `AutoClip` — local long-video-to-shorts clipping tool with MCP (MIT); `Gemini Nano Banana 3` — Google image model with layer separation, layered live-text SVG and up to 8K; `Real-ESRGAN` — BSD-3-Clause 4x upscaler (maintenance paused since August 2024).
  - **🎮 Game Dev & Assets (`04-game-dev`, +1):** `plinkfx` — 274 parametric sound effects with a 3.1 kB player (sounds CC0 1.0, code MIT).
  - **📚 Education, Learning & Research (`05-education-and-research`, +1):** `Anthropic Formal Math` — preliminary Claude-written math papers with Lean 4 proofs (not peer reviewed).
  - **🖥️ Local AI, Serving & Infrastructure (`06-local-ai-and-infra`, +4):** `oMLX` (Apple Silicon server), `Magnitude` (GPU+RAM+SSD MoE engine), `Basalt` (NVIDIA Blackwell engine) — vendor speed figures are their own; `CrossDesk` — WebRTC remote desktop (GPL-3.0).
  - **🛡️ Security & OSINT (`07-security-and-osint`, +1):** `Infisical` — open-source secrets management with an agent vault (core MIT Expat, `ee/` separately licensed).
  - Skipped as already listed: `Orca`, `Chrome DevTools MCP`, `awesome-design-md`, `Diagram Design`, `Stitch Skills`, `last30days-skill`, `pixelfx`. Not added: `Heretic` (archived on 2026-11-28; already listed) and `bitcoin/bitcoin` (a mention only, not an agent tool). Tools hosted on GitHub are listed by their repo URL; Gemini Nano Banana 3 has no repo, so it carries no star count.
- **Trends (2026-12-09):** added "Hardware-Tuned Local Inference Engines: Blackwell-Only, SSD-Tiered, Apple Silicon" (Basalt, Magnitude, oMLX; links the weekly GitHub trending post), refreshed the game-dev bullet with `plinkfx`, and dropped the stalest bullet ("Agent-Operated Domain Engines & Studios via CLI/MCP") from "Latest AI Agent Trends" (EN and KO).
- **Star refresh (2026-12-09):** 226 repos updated, 1 repo not found (`kyopark2014/llm-agent-book`, HTTP 404). `stars_week_delta` stays empty until a snapshot at least 7 days old exists (earliest is 2026-12-06).

### Changed
- **News update 2026-12-07 (second pass: GitHub TOP 10 review, Sculta, OpenGame):** all 12 tools in the day's verified list were already in the catalog, so **no new entries** (still 235). Fixes instead of duplicates:
  - `Forma` → **`Sculta (구 Forma)`** (`https://github.com/wrong-nebula/sculta`; the project, crate, CLI, npm package `sculta-3d` and MCP server were renamed); description and English name updated.
  - `ComfyUI` URL moved to `https://github.com/Comfy-Org/ComfyUI` (was `comfyanonymous/ComfyUI`).
  - Moved repos that returned 404 now point at their live repos: `Archify` → `tt-a1i/archify`, `Meetily` → `Zackriya-Solutions/meetily`, `OpenMAIC` → `THU-MAIC/OpenMAIC`. `VoiceStudio` (`debpalash/VoiceStudio`) and `LLM Agent Book` (`kyopark2014/llm-agent-book`) still return 404 and have no clear successor, so they are left unchanged.
  - `Agency Agents`, `Ponytail` and `ruflo` now link the GitHub TOP 10 review deep dive.
- **Trends:** "Parallel Multi-Agent Execution & Worktree Orchestration" replaced by **Token-Saving & Verification Layers Around Coding Agents** (Headroom, Ponytail, Cloudflare security-audit skill; links the TOP 10 review); the domain-engine bullet now says Sculta (formerly Forma).
- **Star refresh (2026-12-07, second run):** 208 entries updated, 2 repos not found (HTTP 404). `stars_week_delta` is still empty (no snapshot 7+ days old yet).
- `scripts/update_stars.py`: `data/stars_history.json` accepts an optional `renames` map (new `owner/repo` → old `owner/repo`) so the weekly delta of a repo whose catalog URL was changed to its new name is still computed against older snapshots; `scripts/add_en_translations.py` tables kept in sync with the new trend and name.

### Changed
- **Latest AI Agent Trends** (EN/KO): added "Agent-Operated Domain Engines & Studios via CLI/MCP" (Forma, OpenGame) and dropped the stalest bullet ("Anti-Slop Design Systems & Code-Driven Motion Graphics").
- `scripts/add_en_translations.py` no longer fails on entries that carry `description_en` inline in `data/tools.json` (those now take precedence over the built-in table), and its trend table matches the current trends.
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
