🌐 **English** | [한국어 (Korean)](README.ko.md)

# 🧰 Agent Toolbox

**Curated Directory of AI Agent Open Source, Skills, MCP Servers, Apps & Tools**

A curated, domain-organized directory of the latest open-source repositories, agent skills, MCP servers, desktop apps, libraries, and learning resources for AI coding agents (Claude Code, Codex, Gemini, etc.).  
Every entry follows a clean **`[Name, Description, URL]`** schema with plain, concise explanations.

[![Version](https://img.shields.io/badge/Version-v1.0.1-brightgreen?style=flat-square)](CHANGELOG.md) ![Total Tools](https://img.shields.io/badge/Tools-433-blue?style=flat-square) ![Categories](https://img.shields.io/badge/Categories-7-green?style=flat-square) ![Guides](https://img.shields.io/badge/Claude%20Code%20Guides-5-purple?style=flat-square) ![Updated](https://img.shields.io/badge/Updated-2027--01--01-orange?style=flat-square)

> ⭐ GitHub star counts as of `2027-01-01` (refreshed by `scripts/update_stars.py`). The web app can sort by **Popular** and **Rising this week**.

## 🔍 Search Tools

> **⚡ Interactive Search Web App (Auto-detects EN/KO):** [**Open Agent Toolbox Search (GitHub Pages)**](https://godstale.github.io/Agent-Toolbox/?lang=en)  
> Filter instantly by keyword, domain category, and tool type.

To search directly inside GitHub, press **`/`** on your keyboard or click a quick-search tag below:

[`🔎 Claude Code`](https://github.com/godstale/Agent-Toolbox/search?q=Claude+Code) [`🔎 MCP`](https://github.com/godstale/Agent-Toolbox/search?q=MCP) [`🔎 Skill`](https://github.com/godstale/Agent-Toolbox/search?q=Skill) [`🔎 Worktree`](https://github.com/godstale/Agent-Toolbox/search?q=Worktree) [`🔎 Sprite`](https://github.com/godstale/Agent-Toolbox/search?q=Sprite) [`🔎 Motion`](https://github.com/godstale/Agent-Toolbox/search?q=Motion) [`🔎 Local LLM`](https://github.com/godstale/Agent-Toolbox/search?q=Local+LLM) [`🔎 OCR`](https://github.com/godstale/Agent-Toolbox/search?q=OCR) [`🔎 Security`](https://github.com/godstale/Agent-Toolbox/search?q=Security) [`🔎 Design`](https://github.com/godstale/Agent-Toolbox/search?q=Design) [`🔎 Godot`](https://github.com/godstale/Agent-Toolbox/search?q=Godot) [`🔎 Memory`](https://github.com/godstale/Agent-Toolbox/search?q=Memory)

## 🔥 Latest AI Agent Trends

- **Languages as Agent Harnesses: Blood, Rattle & Three Derived Tools**: Beyond prompts and skills, languages designed for AI agents themselves are appearing. Blood from the OpenCode team Anomaly (MIT, pre-alpha) aims to cut re-checking after an edit to about 0.2 seconds with incremental checks and selective tests, while Anthropic Rattle (Apache-2.0) is a research language that verifies AI-written systems code with a proof assistant. Derived tools such as Blood Browser, Bloodshot, and Firecrawl Blood appeared quickly, but real web scraping was about as fast as the Rust version, fcb has no JavaScript rendering, and Blood itself promises no backward compatibility. — [Deep Dive (KR)](https://godstale.mycafe24.com/?p=1270)
- **Three Checks Before Switching On an Agent Tool: Access, Data Egress & License (srt, NOCA, Anarlog, MLflow)**: This week's GitHub trending list shows the same pre-flight checks for agent tools. Anthropic srt (Apache-2.0, beta) blocks file writes and network access but allows reads everywhere by default, so you must set denyRead yourself, and NVIDIA NOCA (v0.0.2) uses the logged-in account's rights on the target machine, so attach it to a blank virtual machine. Anarlog can send meeting content out if only one of its transcription and summary models is local, MLflow ships with anonymous telemetry on, and the Deep-Live-Cam model is for non-commercial research only. — [Deep Dive (KR)](https://godstale.mycafe24.com/?p=1268)
- **MCP Bridges Spread to 3D, CAD & Game Engines: Epic's Official Unreal Plugin, Blender MCP & RhinoMCP**: MCP bridges that let coding agents operate 3D, CAD, and game engine software directly are multiplying. Epic Games built an MCP server into Unreal Engine 5.8+ and published an official Claude Code skill plugin (MIT), and in architecture RhinoMCP (MIT) draws plans inside Rhino 8. Blender MCP is a community project (GPL-3.0), Rhino and Unreal need setup first, and architectural drawings still need a professional to check code and permit rules. — [Deep Dive (KR)](https://godstale.mycafe24.com/?p=1262)
- **Looped Transformers Reach Open Weights: Inkling 2 Mini, Sabi Noema 1.5 & GLM-5.4**: Looped transformers, which pass some middle layers through the model several times to add compute depth without adding parameters, are now showing up in open-weight models. Inkling 2 Mini repeats 12 of its 24 layers three times for a 48-layer effect (Apache-2.0), Sabi Noema 1.5 applies LoopRes (R=2) to Qwen3.8-27B, and GLM-5.4 repeats 28 of its 78 layers twice for a 106-layer depth. Standard inference engines can skip the repeated pass and need a patch, GLM-5.4 is about 780 GB under a custom license, and the benchmark figures are the developers' own measurements. — [Deep Dive (KR)](https://godstale.mycafe24.com/?p=1242)

## 📖 Claude Code Usage Guides & Changelog Handbook

> Practical usage guides and workflow updates for Claude Code based on Anthropic's latest official documentation (Nov–Dec 2026), Opus 5.5 prompting guidelines, team talks, and recent feature releases.  
> 👉 [**Open Full Guide Hub (`08-claude-code-guides/README.md`)**](08-claude-code-guides/README.md) · [**Interactive Web Guide Page (GitHub Pages)**](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

| # | Guide | Topic | Summary | Read |
|---:|---|---|---|---|
| 1 | **Updated Claude Code Best Practices (Nov 2026 Official Docs)** | `Best Practices` | Based on Anthropic's Nov 25, 2026 Best Practices update: 3 old habits to drop (emphasis shouting, legacy thinking phrases, bloated CLAUDE.md), 2 essential habits (specific specs/interviewing, self-verification evidence), and 3 emergency recovery buttons (Esc, /rewind, /clear). | [Read](08-claude-code-guides/01-official-best-practices-2026-11.md) |
| 2 | **Modern Claude Code Setup: Auto Mode, Deny Lists, Sandbox, Hooks & Security** | `Setup & Security` | Official setup principles from Anthropic's Claude Code team (Lydia Hallie): Auto Mode as default (14% human vs 89% classifier), permissions.deny hard blocks, /sandbox OS isolation, exit 2 verification hooks, and defending against .claude/settings.json supply-chain poisoning. | [Read](08-claude-code-guides/02-permissions-security-and-setup.md) |
| 3 | **Verification Pipeline, Code Mode, Model Selection & Expert Prompt Patterns** | `Verification & Prompts` | Consolidated engineering workflows from the last 2 weeks: Claude Code team's verify skill, 3 high-ROI test types & commit gates, experimental Code Mode, Anthropic's 4-model selection playbook, and expert prompt/critic-loop patterns from 50 Fable 5.2 projects. | [Read](08-claude-code-guides/03-verification-and-prompt-patterns.md) |
| 4 | **Claude Projects (Beta), Desktop Tips, 7 New Features & API Credits** | `New Features` | Guide to coordinator-driven Claude Projects (Beta), Desktop app productivity tips (/btw, panes, visual annotations), Anthropic's 7 new workspace features (Meetings, Whiteboards, Sheets, Data, Interactive Connectors, Themes, Advisor), and claiming Max/Ultra monthly API credits. | [Read](08-claude-code-guides/04-projects-desktop-and-workspace-features.md) |
| 5 | **Anthropic Opus 5.5 Prompting: 12 Official Commandments** | `Opus 5.5 Prompting` | Summary of Anthropic's 12 Commandments for Opus 5.5 prompting: starting at medium effort with cache-preserving mid-session switching, AGENTS.md support, preventing sluggish long-thread follow-ups, self-managed checklists, time budgets, design systems, and PIL/OpenCV zoom/crop tooling. | [Read](08-claude-code-guides/05-opus-5-5-prompting-12-commandments.md) |

## 📂 Categories

| Category | Count | What's Inside | Folder |
|---|---:|---|---|
| 💻 **Coding & Dev Workflows** | 124 | Coding agent skills, multi-agent orchestration & harnesses, code review & knowledge graphs, browser/desktop automation, and dev CLIs | [`01-coding-and-dev/`](01-coding-and-dev/README.md) |
| ⚡ **Productivity, Collaboration & Business** | 50 | Office & document automation, agent memory & wikis, meeting notes, web research, marketing/SEO, personal finance, and smart home | [`02-productivity-and-business/`](02-productivity-and-business/README.md) |
| 🎨 **Media, Design & Creative** | 95 | AI video & motion graphics, voice (TTS/STT) & music, image/3D/CAD generation, web graphics, and anti-slop UI/UX design skills | [`03-media-and-creative/`](03-media-and-creative/README.md) |
| 🎮 **Game Dev & Assets** | 50 | Godot & Bevy agent skills, 2D sprite sheet & pixel-art animation generators, pixel VFX libraries, and free game assets | [`04-game-dev/`](04-game-dev/README.md) |
| 📚 **Education, Learning & Research** | 23 | Open AI curricula, personal AI tutors & classrooms, academic paper & scientific research pipelines, and prompt references | [`05-education-and-research/`](05-education-and-research/README.md) |
| 🖥️ **Local AI, Serving & Infrastructure** | 77 | Local LLM inference & fine-tuning engines, LLM gateways, ultra-light edge models, document parsing/OCR, and agent sandboxes | [`06-local-ai-and-infra/`](06-local-ai-and-infra/README.md) |
| 🛡️ **Security, Reverse Engineering & OSINT** | 14 | Security audit skills & CLIs, skill malware scanners, reverse engineering & clean-room analysis, OSINT, and self-hosted auth | [`07-security-and-osint/`](07-security-and-osint/README.md) |

## 📋 Quick Browse

Expand any category below, or open its folder `README.md` for subcategory tables.

<details>
<summary><strong>💻 Coding & Dev Workflows (124)</strong> — click to expand</summary>

👉 [Open full category page (`01-coding-and-dev/README.md`)](01-coding-and-dev/README.md)

| Name | Description | URL |
|---|---|---|
| **Superpowers** | Structured coding workflow skills covering spec verification, planning, TDD, and two-stage code review (pick only the sub-skills you need). | [Link](https://github.com/obra/superpowers) |
| **Matt Pocock Skills (incl. Grill-me)** | Practical AI coding skills by Matt Pocock, including interview-style design critique (Grill-me) and session retrospectives (/retro). | [Link](https://github.com/mattpocock/skills) |
| **addyosmani/agent-skills** | Production-grade coding agent skills by Addy Osmani covering spec, plan, build, test, review, simplify, and ship stages. | [Link](https://github.com/addyosmani/agent-skills) |
| **pstack (Lauren Tan)** | Practical coding agent plugin and skill suite by Lauren Tan for structured implementation and verification loops. | [Link](https://github.com/cursor/plugins/tree/main/pstack) |
| **Andrej Karpathy Skills** | Guidelines a third party distilled into a single CLAUDE.md from Andrej Karpathy's observations on LLM coding pitfalls (not by Karpathy himself; the repo has no LICENSE file). | [Link](https://github.com/multica-ai/andrej-karpathy-skills) |
| **Ponytail** | Concise senior-developer style coding skill focused on saving tokens and avoiding over-engineered code. | [Link](https://github.com/DietrichGebert/ponytail) |
| **unclebob/ub-mode** | Agent skill applying Robert C. Martin's (Uncle Bob) Clean Code discipline and TDD workflow. | [Link](https://github.com/unclebob/ub-mode) |
| **GoogleChrome/modern-web-guidance-src** | Official Google Chrome skill and CLI guiding coding agents to use modern HTML, CSS, native browser APIs, and Baseline standards. | [Link](https://github.com/GoogleChrome/modern-web-guidance-src) |
| **anthropics/skills (incl. Skill Creator)** | Official Anthropic agent skills repository, including document workflows (pptx, xlsx) and Skill Creator for building and evaluating skills. | [Link](https://github.com/anthropics/skills) |
| **Supabase Agent Skills** | Official skills teaching coding agents how to manage Supabase databases, authentication, and migrations. | [Link](https://github.com/supabase/agent-skills) |
| **Vercel Agent Skills** | Official Vercel Labs skills for Next.js, React Server Components, and deployment best practices. | [Link](https://github.com/vercel-labs/agent-skills) |
| **Google Cloud Skills (google/skills)** | Official Google repository packing 100+ agent skills for working with Google Cloud Platform (GCP) services. | [Link](https://github.com/google/skills) |
| **android/skills** | Official Google agent skills for Android development including CameraX and Jetpack Compose. | [Link](https://github.com/android/skills) |
| **affaan-m/ECC (Everything Claude Code)** | Large-scale agent harness bundling specialized sub-agents (planning, review, security), hooks, and hundreds of workflow skills. | [Link](https://github.com/affaan-m/ECC) |
| **Paseo** | Multi-agent workspace running Claude Code, Codex, and other agents in parallel isolated Git worktrees with web and mobile control (Apache-2.0; third-party components excluded). | [Link](https://github.com/getpaseo/paseo) |
| **Worktrunk** | CLI tool that assigns separate Git worktree folders to parallel coding agents and merges results cleanly. | [Link](https://github.com/max-sixty/worktrunk) |
| **OpenRig** | Agent orchestration framework separating responsibilities between lead and worker agents. | [Link](https://github.com/mvschwarz/openrig) |
| **ruflo** | Multi-agent orchestration layer built on top of Claude Code and Codex. | [Link](https://github.com/ruvnet/ruflo) |
| **DeepSeek Harness / DSH Desktop** | Plugin-based execution harness unifying models, tools, skills, and run histories for AI agents. | [Link](https://github.com/deepseek-ai/deepseek-harness) |
| **Google Research Harness²** | Research repository exploring self-improving agent execution harnesses through automated experimentation. | [Link](https://github.com/google-research/harness2) |
| **GSD (Get Sh*t Done)** | Spec-driven AI development framework designed to keep context windows clean and focused. (The repo has been archived since 2026-05-31.) | [Link](https://github.com/gsd-build/get-shit-done) |
| **Agency Agents** | Desktop app and CLI for browsing and installing specialized developer, architect, and domain agent personas. | [Link](https://github.com/msitarzewski/agency-agents) |
| **codex-plugin-cc** | Plugin that lets you invoke OpenAI Codex directly from inside a Claude Code session for reviews or sub-tasks. | [Link](https://github.com/openai/codex-plugin-cc) |
| **t3code** | App that manages Claude Code, Codex, Cursor, and other agents on your PC from web, desktop, and phone, with a chat-first UI, Visual Replies, approval-based Guest Links, and T3 Connect remote access (MIT; trademarks separately restricted). | [Link](https://github.com/pingdotgg/t3code) |
| **OpenMausBot** | Open-source local desktop app managing Claude, Codex, and other CLI agents inside a messaging-style interface with permission controls. | [Link](https://github.com/milind-soni/OpenMausBot) |
| **Nodeterm** | Infinite-canvas desktop app displaying multiple AI agent terminals as visual nodes for at-a-glance monitoring. | [Link](https://github.com/eneskirca/nodeterm) |
| **Hermes Agent** | Open-source local AI agent and bot-mode execution framework by Nous Research. | [Link](https://github.com/NousResearch/hermes-agent) |
| **codebase-memory-mcp** | Local MCP server that indexes an entire codebase into an offline Tree-sitter knowledge graph to drastically cut search tokens. | [Link](https://github.com/DeusData/codebase-memory-mcp) |
| **Trail-code (formerly Graft)** | Self-learning local context layer that builds function call maps and reports change blast radius on every prompt. | [Link](https://github.com/trailhq/trail-code) |
| **code-review-graph** | Builds a repository dependency graph so AI reviewers only read the files relevant to a change. | [Link](https://github.com/tirth8205/code-review-graph) |
| **open-code-review** | Code review tool from Alibaba separating deterministic rule matching from LLM-based contextual judgment. | [Link](https://github.com/alibaba/open-code-review) |
| **plannotator** | Browser UI for reviewing agent plans and diffs with inline comments in one pass, featuring a unified Inbox collecting questions and review requests from multiple agents. | [Link](https://github.com/backnotprop/plannotator) |
| **Understand-Anything** | Multi-agent plugin combining Tree-sitter analysis and interactive web dashboards to map large codebases. | [Link](https://github.com/KnowifyLab/Understand-Anything) |
| **Graphify** | Lightweight CLI and skill converting code, docs, and PDFs into a queryable local Tree-sitter knowledge graph. | [Link](https://github.com/Graphify-Labs/graphify) |
| **Archify** | Converts codebases or system descriptions into clear architecture diagrams automatically. | [Link](https://github.com/tt-a1i/archify) |
| **NVIDIA SkillEvaluator** | Multi-tier open-source framework from NVIDIA to validate agent skills (SKILL.md) for schema, security, and behavioral lift. | [Link](https://github.com/NVIDIA/SkillEvaluator) |
| **chrome-devtools-mcp** | Official Google MCP server letting agents open real Chrome DevTools to inspect network, console, and performance (BSD-3-Clause). | [Link](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| **vercel-labs/agent-desktop** | Open-source Rust CLI and skill letting agents operate macOS, Windows, and Linux desktop apps via OS accessibility trees. | [Link](https://github.com/vercel-labs/agent-desktop) |
| **vercel-labs/agent-browser** | Minimal CLI enabling AI agents to navigate and interact with web browsers through shell commands. | [Link](https://github.com/vercel-labs/agent-browser) |
| **browser-use** | Open-source Python framework enabling LLM agents to autonomously click, type, and navigate web pages. | [Link](https://github.com/browser-use/browser-use) |
| **Playwright** | Microsoft's open-source cross-browser automation and end-to-end UI testing framework. | [Link](https://github.com/microsoft/playwright) |
| **tester-army/e2e** | End-to-end testing framework that lets you mix natural-language test steps with standard code assertions. | [Link](https://github.com/e2e-inc/e2e) |
| **Google ARTEMIS** | Google's UI testing agent that automatically drives and tests Android apps from natural-language instructions. | [Link](https://github.com/google/artemis) |
| **CLI-Anything** | Skill and wrapper toolkit that exposes GUI programs and general software as agent-friendly CLI commands. | [Link](https://github.com/HKUDS/CLI-Anything) |
| **JetBrains Thinkrail** | Lightweight desktop AI coding tool from JetBrains Incubator with the open-source pi coding agent built in. | [Link](https://github.com/JetBrains/thinkrail) |
| **Open Interpreter** | Open-source terminal coding agent that lets local and open-weight models write and execute code directly. | [Link](https://github.com/openinterpreter/openinterpreter) |
| **Ghostty** | Fast, lightweight, GPU-accelerated native terminal emulator for macOS and Linux. | [Link](https://github.com/ghostty-org/ghostty) |
| **Expo Exact** | AI-friendly, Rust-backed cross-platform runtime by Expo for building web, macOS, iOS, and Linux apps without React. | [Link](https://github.com/expo/exact) |
| **drawDB** | Browser-based open-source database ERD editor and SQL generator requiring zero setup. | [Link](https://github.com/drawdb-io/drawdb) |
| **Appwrite** | Open-source Backend-as-a-Service (BaaS) providing auth, databases, storage, functions, and hosting in one stack. | [Link](https://github.com/appwrite/appwrite) |
| **Floci** | Lightweight local cloud emulator for running AWS-shaped services (S3, etc.) locally with zero cloud account or paid gates. | [Link](https://github.com/floci-io/floci) |
| **Arcane** | Clean, self-hosted web UI for managing Docker containers, volumes, networks, and Compose stacks. | [Link](https://github.com/getarcaneapp/arcane) |
| **Coder** | Self-hosted platform provisioning isolated remote dev environments for developers and AI agents via Docker and Terraform. | [Link](https://github.com/coder/coder) |
| **Supabase CLI** | Official command-line tool for managing Supabase database migrations, Edge Functions, and local stacks. | [Link](https://github.com/supabase/cli) |
| **Vercel CLI** | Official CLI for controlling deployments, previews, and environment variables directly from agent loops. | [Link](https://github.com/vercel/vercel) |
| **GitHub CLI (gh)** | Official GitHub CLI for managing issues, pull requests, Actions workflows, and releases from the terminal. | [Link](https://cli.github.com/) |
| **Google MCP Toolbox (genai-toolbox)** | Open-source MCP server toolbox by Google for connecting AI agents to databases and cloud services. | [Link](https://github.com/googleapis/mcp-toolbox) |
| **awesome-mcp-servers** | Curated community directory of Model Context Protocol (MCP) servers organized by use case. | [Link](https://github.com/punkpeye/awesome-mcp-servers) |
| **public-apis** | Essential developer bookmark listing free public APIs across dozens of categories. | [Link](https://github.com/public-apis/public-apis) |
| **claude-quickstarts** | Official starter templates from Anthropic for rapidly building Claude API and agent projects. | [Link](https://github.com/anthropics/claude-quickstarts) |
| **claude-code-tips** | Community guide compiling practical tips and workflow tricks for getting more out of Claude Code. | [Link](https://github.com/ykdojo/claude-code-tips) |
| **RAD Debugger** | Native multi-process debugger open-sourced by Epic Games (Windows, with early Linux support). | [Link](https://github.com/EpicGames/raddebugger) |
| **LLVM Project** | Modular compiler and toolchain infrastructure powering Rust, Swift, Clang, and modern code optimization. | [Link](https://github.com/llvm/llvm-project) |
| **{fmt}** | Modern open-source C++ text formatting library offering fast, safe, Python-like syntax. | [Link](https://github.com/fmtlib/fmt) |
| **Modular Mojo** | High-performance programming language combining Python-friendly syntax with systems-level speed for AI. | [Link](https://github.com/modular/modular) |
| **LoopForge** | Open-source workspace by Tencent for delegating and coordinating team-level software tasks across AI agents. | [Link](https://github.com/Tencent/LoopForge) |
| **AG-UI** | Open standard protocol connecting AI agents to web and app frontends, designed to complement MCP and A2A. | [Link](https://github.com/ag-ui-protocol/ag-ui) |
| **Gortex** | Go-based local code knowledge graph engine (Tree-sitter across 257 languages) exposing MCP/CLI queries to cut agent token usage. | [Link](https://github.com/zzet/gortex) |
| **fast-anything** | Targeted acceleration tool that rewrites only the performance-critical parts of a project into Rust. | [Link](https://github.com/EL4CTEO/fast-anything) |
| **rust-anything** | CLI and agent skill for migrating apps to Rust piece by piece while automatically proving behavioral parity against the original code. | [Link](https://github.com/erkamyaman/rust-anything) |
| **AppStoreCompliance** | Pre-submission checker and playbook detecting 120+ Apple App Store and Google Play rejection triggers, privacy manifests, and compliance gaps. | [Link](https://github.com/mjmirza/app-store-compliance) |
| **MADR** | Markdown template standard for writing Architectural Decision Records (ADRs) and versioning them in Git, so agents and teammates share the context and trade-offs behind design decisions. | [Link](https://github.com/adr/madr) |
| **Orca** | Open-source agent IDE that runs your own Claude Code, Codex, Grok and other subscribed agents in parallel on desktop, mobile, and remote runtimes with Git worktree isolation and bots (MIT). | [Link](https://github.com/stablyai/orca) |
| **OpenCode** | Vendor-neutral MIT open-source AI coding agent for terminal and desktop that switches between build and read-only plan modes with the Tab key. | [Link](https://github.com/anomalyco/opencode) |
| **Vercel Skills CLI** | Vercel Labs' open CLI (npx skills, MIT) for installing and managing agent skills across many AI coding agents; also used to install OpenGame's entry skill. | [Link](https://github.com/vercel-labs/skills) |
| **OpenUI** | MIT open-source generative UI framework (site: openui.com) that renders LLM responses as native UI in React, Vue, Svelte, mobile, and messengers (Slack, Discord, etc.) via OpenUI Lang, a token-saving streaming language. | [Link](https://github.com/thesysdev/openui) |
| **OpenUI Agent Skill** | Official Agent Skill that helps AI coding agents such as Claude Code, Codex, and Cursor design and debug generative UI apps built on the OpenUI component library and OpenUI Lang. | [Link](https://github.com/thesysdev/skills/tree/main/skills/openui) |
| **OpenWorker** | Andrew Ng's local-first desktop AI assistant and Harness SDK with approval gates, Ollama local models, and 25+ external tool integrations (MIT, still beta). | [Link](https://github.com/andrewyng/openworker) |
| **QM (Quartermaster)** | Multiplayer team AI agent harness that Y Combinator built for internal use and open-sourced under MIT, with Slack and web integration, isolated workspaces, and permission controls (needs team self-hosting). | [Link](https://github.com/yc-software/qm) |
| **Claude Code** | Anthropic's AI coding agent for terminal, IDE, and SDK; since v2.1.334 the default auto-compact threshold on 1M-context models sits near 400K tokens, adjustable via /autocompact, /config, or an environment variable. | [Link](https://github.com/anthropics/claude-code) |
| **Google Anneal** | Alpha-stage Google open-source framework (Apache-2.0) that extracts Rust MIR through Cargo and verifies unsafe-code specifications and proofs in Lean 4, reporting proven, assumed, and failing claims. | [Link](https://github.com/google/anneal) |
| **OpenAI Codex Capture Plugin** | Official optional OpenAI plugin where Codex drives your running app to produce screenshots, before-and-after pairs, or short demo videos and attach them to a GitHub PR or GitLab MR; review for sensitive data before sharing. | [Link](https://help.openai.com/en/articles/20001731-capturing-screenshots-and-videos-in-codex) |
| **ICM Architect** | MIT agent skill that designs agent workflows as numbered folders and Markdown files, or restructures an existing folder that way. | [Link](https://github.com/RinDig/icm-architect) |
| **OpenCLI** | Apache-2.0 tool that drives your logged-in Chrome session through an extension and local daemon, turning 170+ websites into CLI commands with JSON output (check each site's terms). | [Link](https://github.com/jackwener/OpenCLI) |
| **Laravel for Rust** | Full-stack Rust web framework on Tokio and Axum from the Laravel team (MIT, early 0.x release). | [Link](https://github.com/laravel/rust) |
| **Paseo Hub** | Self-hosted automation control plane that routes GitHub, Linear, Slack, and Discord events and schedules into agent sessions on local Paseo daemons (Apache-2.0). | [Link](https://github.com/getpaseo/hub) |
| **better-claude** | MIT-licensed set of small Claude Code plugins and mods, including /timeline Git-snapshot rollback, voice recap, pasted-image preview, and a subscription usage meter. | [Link](https://github.com/midudev/better-claude) |
| **claude-code-mods (hamzafer)** | MIT-licensed repo of function-hook based Claude Code mods and themes, such as next-step prompt suggestions, an account usage bar, and a security guard. | [Link](https://github.com/hamzafer/claude-code-mods) |
| **awesome-claude-code-mods** | CC0-1.0 community directory indexing 9,500+ Claude Code mods together with what each one can access before you install it. | [Link](https://github.com/karanb192/awesome-claude-code-mods) |
| **Herdr** | Lightweight agent-native terminal runtime and multiplexer written in Rust that tracks coding-agent state (working/idle/blocked) and keeps sessions running in the background (Apache-2.0). | [Link](https://github.com/herdrdev/herdr) |
| **OpenAI Plugins** | Official OpenAI collection of Codex plugins connecting 60+ external services such as Figma, Notion, GitHub, and Slack (no license file in the repo). | [Link](https://github.com/openai/plugins) |
| **claude-code-best-practice** | Community reference repo that keeps 80+ sourced Claude Code tips up to date with new releases (MIT). | [Link](https://github.com/shanraisshan/claude-code-best-practice) |
| **Context7** | MCP tool that feeds current official library docs to coding agents in real time to reduce outdated-syntax mistakes (MIT). | [Link](https://github.com/upstash/context7) |
| **Monid** | Open-source router that connects agent tools and social-data lookups in one place; the repo describes it as 'OpenRouter for agent tools' (MIT). | [Link](https://github.com/monid-ai/monid) |
| **Gemini Skills** | Official Google skills that guide coding agents to follow the current Gemini API conventions (Apache-2.0). | [Link](https://github.com/google-gemini/gemini-skills) |
| **Anthropic Claude Plugins Official** | Official Claude Code plugin directory maintained by Anthropic (Apache-2.0). | [Link](https://github.com/anthropics/claude-plugins-official) |
| **gstack** | Agent skill set released by Y Combinator CEO Garry Tan, covering real-browser QA, code review, and blocking of risky commands (MIT). | [Link](https://github.com/garrytan/gstack) |
| **Caveman** | Skill and local proxy that keep code and numbers but trim filler prose to cut agent token usage (Apache-2.0). | [Link](https://github.com/JuliusBrussee/caveman) |
| **DeepSeek 3FS** | DeepSeek's high-performance distributed file system for AI training and inference, with added erasure coding and a dedicated KVCache path (MIT). | [Link](https://github.com/deepseek-ai/3FS) |
| **PR-Agent** | Open-source review tool that flags code issues and missing tests from a /review comment on a GitHub PR; the repo moved from qodo-ai to The-PR-Agent (MIT). | [Link](https://github.com/The-PR-Agent/pr-agent) |
| **Elephant-Goldfish Model** | Google open-source plugin that separates a context-rich design agent (elephant) from a fresh-eyed review agent with no context (goldfish) (Apache-2.0). | [Link](https://github.com/google/elephant-goldfish-model) |
| **claw-code** | Experimental Rust terminal coding tool developed and maintained by AI agents without human intervention; the project presents itself as a museum piece, so adopt with care (MIT). | [Link](https://github.com/ultraworkers/claw-code) |
| **FreeHand** | Minimal agent harness from Microsoft Research with a roughly 200-word prompt, a single bash tool, self-managed context, and cost/token gauges (MIT). | [Link](https://github.com/microsoft/FreeHand) |
| **DSH Go** | Community client (unofficial) for running and remotely controlling DeepSeek Harness, Claude Code, Codex, and Antigravity from mobile and desktop (AGPL-3.0). | [Link](https://github.com/ccch1mneyyy/dsh-Go) |
| **Freefall** | Open-source alternative to OpenAI Skydive that works from voice and screen, runs in the background on macOS, and offers a Windows/Linux preview (MIT). | [Link](https://github.com/walidboulanouar/freefall) |
| **DeskDive** | Computer-use agent shipped as a single Rust binary under 21 MiB, with fast local screen capture and instant control takeback (Apache-2.0). | [Link](https://github.com/lymvista/DeskDive) |
| **NVIDIA NOCA** | NVIDIA computer-use agent that adds safety through three isolation layers (host, OpenShell sandbox, target VM) and external deterministic verification (Apache-2.0). | [Link](https://github.com/NVIDIA/NOCA) |
| **Gemini Computer Use (Mac)** | Gemini agent feature that operates apps and files in a separate background virtual screen on Apple Silicon Macs with macOS 15+ (free for personal accounts in four countries including Korea from 2026-12-15; English only for now). | [Link](https://blog.google/innovation-and-ai/products/gemini-app/computer-use-mac/) |
| **OpenAI Skydive** | OpenAI desktop agent for paid ChatGPT plans (Pro, Business) that works on the real macOS screen with a live cursor and voice (paid plans only). | [Link](https://openai.com/index/meet-skydive/) |
| **RSCode** | Open-source code editor reimplemented in Rust, aiming to stay compatible with existing VS Code settings and extensions (Apache-2.0). | [Link](https://github.com/rokartur/rscode) |
| **Agent Theater** | Plugin that reads Claude Code's local work logs and shows them as a live 2D pixel-art stage (PolyForm Internal Use 1.0.0, internal use only). | [Link](https://github.com/tarqmamdouh/agent-theater) |
| **claude-image-view** | Mod that shows pasted images as thumbnails in the terminal Claude Code input instead of an [Image #1] placeholder (MIT). | [Link](https://github.com/jarrodwatts/claude-image-view) |
| **Pi** | Minimal AI agent toolkit with a unified LLM API, agent loop, TUI, and coding agent CLI (MIT). Access controls are light, so run it in an isolated environment on PCs holding sensitive files. | [Link](https://github.com/earendil-works/pi) |
| **OpenClaw** | Personal AI assistant that runs on your own PC and handles tasks through 20+ messengers and scheduled jobs (MIT). Prompts go to the connected LLM provider, so limit folder and account permissions first. | [Link](https://github.com/openclaw/openclaw) |
| **Mobile Dive** | Standalone iOS app that brings Skydive-style screen-aware control to the iPhone, using Apple CoreDevice and a local VPN for voice-driven app search and map directions (Apache-2.0). | [Link](https://github.com/PallavAg/mobile-dive) |
| **Reverse API Engineer** | Analyzes the network traffic of a normal browsing session to generate typed Python or TypeScript API clients and MCP server code (MIT). Check the target site's automated-access terms first. | [Link](https://github.com/kalil0321/reverse-api-engineer) |
| **Obscura** | Headless browser for AI agents and scraping, rebuilt in Rust and V8 with built-in CDP (Playwright, Puppeteer) and MCP support (Apache-2.0). Screenshot rendering mode costs more memory and time. | [Link](https://github.com/h4ckf0r0day/obscura) |
| **300 Free Resource Websites** | Curated list of 300 free websites across 19 fields such as design, development, and security, with link status plus sign-up and watermark conditions noted for each (no license stated). | [Link](https://github.com/Moh4696/300-free-resource-websites) |
| **Agentic Awesome Skills** | Collection of 4,009+ reusable agent skills with AAS Core, which analyzes a project and installs only the skills it needs (MIT). External skills can contain scripts, so review before installing. | [Link](https://github.com/sickn33/agentic-awesome-skills) |
| **Cost X-Ray** | Local proxy diagnostic that shows what Claude Code and Codex actually send to the API and how much each built-in tool, MCP server, skill, and conversation costs in tokens and dollars (MIT, macOS and Linux). | [Link](https://github.com/tigerless-labs/cost-xray) |
| **Blood** | Experimental programming language from the OpenCode team (Anomaly) designed for AI coding agents as primary users, with roughly 0.2-second incremental checks and automatic shrinking of failing inputs (MIT, early stage). | [Link](https://github.com/anomalyco/blood) |
| **MLflow** | Open-source AI engineering platform that traces agent and LLM app calls, tokens, and latency, and in v3.19.0 turns real traces into evaluation and regression datasets (Apache-2.0). Anonymous telemetry is on by default, so set MLFLOW_DISABLE_TELEMETRY=true on internal servers. | [Link](https://github.com/mlflow/mlflow) |
| **Blood Browser** | Lightweight headless browser written from scratch in Blood without Chromium, a 26 MB single file that supports Playwright, Puppeteer, Selenium, and MCP (MIT). It is a new implementation, so check site compatibility yourself. | [Link](https://github.com/context-dot-dev/blood-browser) |
| **Cursor Plugins** | Official Cursor repository collecting 638 plugins beyond dev tools and SaaS, such as Gopuff grocery ordering, Tesla vehicle commands, and Eight Sleep bed temperature. Many consumer and finance plugins assume Grok Bot, so check client support first; the repo root has no single LICENSE file. | [Link](https://github.com/cursor/plugins) |

</details>

<details>
<summary><strong>⚡ Productivity, Collaboration & Business (50)</strong> — click to expand</summary>

👉 [Open full category page (`02-productivity-and-business/README.md`)](02-productivity-and-business/README.md)

| Name | Description | URL |
|---|---|---|
| **OfficeCLI** | Single-binary CLI for automating Word, Excel, and PowerPoint edits without installing Microsoft Office. | [Link](https://github.com/iOfficeAI/OfficeCLI) |
| **Taskwarrior** | Lightweight, fast open-source command-line task and issue tracker. | [Link](https://github.com/GothenburgBitFactory/taskwarrior) |
| **Obsidian** | Markdown-based personal knowledge app widely paired with Claude Code for local personal-assistant wikis. | [Link](https://obsidian.md/) |
| **Meetily** | Local-first open-source AI meeting assistant providing real-time transcription, speaker diarization, and summaries without cloud upload. | [Link](https://github.com/Zackriya-Solutions/meetily) |
| **i-have-adhd** | Response-style skill that forces AI agents to lead with the conclusion instead of burying answers under long preambles. | [Link](https://github.com/ayghri/i-have-adhd) |
| **claude-mem** | Summarizes session work and restores only relevant context in future sessions to mitigate context loss. | [Link](https://github.com/thedotmack/claude-mem) |
| **OpenViking** | Dedicated context database designed for AI agents to store and retrieve long-term memory systematically. | [Link](https://github.com/volcengine/OpenViking) |
| **Hindsight** | Memory system that accumulates past agent sessions and reflections to inform later decisions; the repo moved to hindsightai/hindsight when Vectorize renamed itself Hindsight AI (MIT). | [Link](https://github.com/hindsightai/hindsight) |
| **context-mode** | MCP plugin that keeps coding-agent tool output in a local sandbox and SQLite FTS5 index to cut context-window use (Elastic License 2.0, not an OSI open-source license). | [Link](https://github.com/mksglu/context-mode) |
| **WeKnora** | Open-source Tencent platform that turns internal documents into an interlinked wiki maintained by agents. | [Link](https://github.com/Tencent/WeKnora) |
| **Semantica** | Graph-based memory infrastructure allowing AI agents to recall context while tracking source provenance. | [Link](https://github.com/semantica-ai) |
| **NVIDIA Auto-Ontology** | Open-source framework that compiles database schemas and business terms into an ontology for reliable natural-language Text-to-SQL. | [Link](https://github.com/NVIDIA/auto-ontology) |
| **Agent-Reach** | Multi-platform web reader letting agents fetch content from X (Twitter), Reddit, YouTube, and web pages without paid APIs. | [Link](https://github.com/Panniantong/agent-reach) |
| **Firecrawl** | Agent-oriented web scraping and crawling tool converting websites into clean LLM-ready markdown and structured data. | [Link](https://github.com/firecrawl/firecrawl) |
| **Scrapling** | Adaptive Python web crawler that relocates target elements when page structures change (MCP supported; follow site terms). | [Link](https://github.com/D4Vinci/Scrapling) |
| **last30days-skill** | Research skill that gathers the past 30 days of discussions across Reddit, X, YouTube, and Hacker News into a single summary. | [Link](https://github.com/mvanhorn/last30days-skill) |
| **NotebookLM Skill (NotebookLM-PI)** | Skill integrating Google NotebookLM research workflows directly into the Claude Code terminal. (The repo has been archived since 2026-09-10.) | [Link](https://github.com/PleasePrompto/notebooklm-skill) |
| **marketingskills** | Collection of 50+ agent skills for marketers covering CRO, copywriting, and SEO. | [Link](https://github.com/coreyhaines31/marketingskills) |
| **claude-seo** | SEO and GEO (Generative Engine Optimization) audit plugin for Claude Code covering technical SEO, schema, and exposure checks. | [Link](https://github.com/AgriciDaniel/claude-seo) |
| **open-seo** | Open-source automated website SEO auditing tool. | [Link](https://github.com/open-seo) |
| **anthropics/knowledge-work-plugins** | Official Anthropic plugins supporting non-engineering roles such as sales, legal, and operations. | [Link](https://github.com/anthropics/knowledge-work-plugins) |
| **anthropics/financial-services** | Official Anthropic agent suite tailored for investment banking and asset management workflows. | [Link](https://github.com/anthropics/financial-services) |
| **Sure (we-promise/sure)** | Self-hosted open-source personal finance and budgeting web app (community continuation of Maybe Finance). | [Link](https://github.com/we-promise/sure) |
| **daily_stock_analysis** | Automated pipeline collecting stock quotes and news for LLM-generated reports sent via email or messenger (educational reference only). | [Link](https://github.com/ZhuLinsen/daily_stock_analysis) |
| **Vibe-Trading** | Open-source personal trading agent framework supporting natural-language strategy design, backtesting, and simulation. | [Link](https://github.com/HKUDS/Vibe-Trading) |
| **Kronos** | Research model trained on financial charts to forecast price movements (not intended for live trading). | [Link](https://github.com/shiyu-coder/Kronos) |
| **Google TimesFM** | Pretrained foundation model from Google Research dedicated to time-series forecasting. | [Link](https://github.com/google-research/timesfm) |
| **JobFinderOS (AI Job Search)** | AI job-search assistant running in Claude Code to score listings, tailor resumes, and prep for interviews. | [Link](https://github.com/matthewprice/JobFinderOS) |
| **Block Buzz** | Collaboration platform by Block where humans and AI agents work together in shared channels. | [Link](https://github.com/block) |
| **Macro Workspace** | Unified workspace combining email, chat, docs, tasks, and agents backed by shared AI memory. | [Link](https://github.com/macro-org) |
| **ha-mcp (Home Assistant MCP)** | MCP server connecting Home Assistant to Claude or ChatGPT for natural-language smart-home control and automation. | [Link](https://github.com/homeassistant-ai/ha-mcp) |
| **AIRI** | Self-hosted open-source AI companion supporting real-time voice chat and playing Minecraft. | [Link](https://github.com/moeru-ai/airi) |
| **WorldMonitor** | Open-source 3D globe dashboard visualizing 65+ live global API feeds (AGPL). | [Link](https://github.com/koala73/worldmonitor) |
| **God's Eye View** | Browser-based 3D globe viewer displaying real-time aircraft, ship, satellite, and traffic data. | [Link](https://github.com/bilawalsidhu/gods-eye-view) |
| **Univer** | Open-source full-stack library for embedding Excel-like spreadsheets, docs, and slide editors directly into web apps. | [Link](https://github.com/dream-num/univer) |
| **Ghost Downloader 3** | Cross-platform open-source multi-threaded download manager handling HTTP files, BitTorrent/Magnet, and M3U8/DASH video streams in one app. | [Link](https://github.com/XiaoYouChR/Ghost-Downloader-3) |
| **AI Job Search** | Local job-search framework built on Claude Code and LaTeX that evaluates postings, tailors CVs and cover letters, and preps interviews (MIT). | [Link](https://github.com/ai-job-search-dev/ai-job-search) |
| **Headroom** | Library, local proxy, and MCP server that compresses tool outputs, logs, JSON, and RAG chunks before they reach the LLM to cut input tokens (Apache-2.0; savings are the maintainers' own benchmarks). | [Link](https://github.com/headroomlabs-ai/headroom) |
| **AFFiNE** | Open-source knowledge management app combining docs and whiteboards with local-first storage and MCP document access (core MIT, parts of the server under a separate license). | [Link](https://github.com/toeverything/AFFiNE) |
| **LangBot** | Open-source bot platform that connects AI agents, workflows, knowledge bases, and plugins to Discord, Slack, LINE, Telegram, WeChat, and other messengers (Apache-2.0). | [Link](https://github.com/langbot-app/LangBot) |
| **Claude Explore** | Claude web and desktop beta feature for browsing curated public and org-shared artifacts, then cloning one with "Make your own" and editing it by chat. | [Link](https://claude.ai/explore) |
| **Knowledge Wiki (Anthropic Quickstart)** | Anthropic's Managed Agents reference notebook (MIT) that reads a document set once into a markdown knowledge wiki keeping sources and conflicts, then lets a small model answer read-only (cost savings are Anthropic's own benchmark figures). | [Link](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) |
| **Flectar Mail** | Ultra-light mail app built on a pure Rust engine without Electron, aiming for about 20 MB of memory at idle (AGPL-3.0, beta; Windows, macOS, Linux, Android, iOS). | [Link](https://github.com/flectar/mail) |
| **anarlog** | Open-source Rust meeting-notes app that records, transcribes, and summarizes local audio directly, with no meeting-room bot (MIT). | [Link](https://github.com/fastrepl/anarlog) |
| **Yogurt** | Free local AI meeting-notes app that records, transcribes, and summarizes meetings on your own computer without a meeting bot (MIT). | [Link](https://github.com/FrigadeHQ/yogurt) |
| **Rusty Teams** | Unofficial lightweight Microsoft Teams client written in Rust, with Korean support and coding-agent draft integration (MIT). | [Link](https://github.com/danieldaeschle/rusty-teams) |
| **Agent Memory** | Long-term memory runtime where Claude Code and Codex share decision records through one local Markdown folder without API keys, with one-line summary search to save tokens (MIT). | [Link](https://github.com/tigerless-labs/agent-memory) |
| **Horizon** | Open-source AI news radar that gathers posts from Hacker News, Reddit, blogs, Bluesky, and GitHub Trending, scores them 0-10 with an LLM, merges duplicates, and writes a daily Markdown briefing (MIT, v2.1.0). A local Ollama model can be connected; scheduled delivery needs its own schedule and channel setup. | [Link](https://github.com/Thysrael/Horizon) |
| **Firecrawl Blood (fcb)** | Experimental lightweight CLI that reimplements the scraping, crawling, mapping, and MCP features of Rust-based Firecrawl Local in Blood (AGPL-3.0). It has no JavaScript rendering, and its makers recommend the Rust version for real use. | [Link](https://github.com/firecrawl/firecrawl-blood) |
| **Karpathy LLM Wiki** | Andrej Karpathy's knowledge-base pattern: raw notes stay immutable sources while a local LLM agent keeps a markdown wiki with index.md and log.md through ingest, query, and lint steps. It is a GitHub Gist write-up, not an installable tool. | [Link](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |

</details>

<details>
<summary><strong>🎨 Media, Design & Creative (95)</strong> — click to expand</summary>

👉 [Open full category page (`03-media-and-creative/README.md`)](03-media-and-creative/README.md)

| Name | Description | URL |
|---|---|---|
| **HyperFrames** | Deterministic code-to-video engine that renders agent-written HTML/CSS/GSAP animations via headless Chrome. | [Link](https://github.com/heygen-com/hyperframes) |
| **Remotion** | Leading open-source framework for creating and rendering motion graphics and videos programmatically with React. | [Link](https://www.remotion.dev/showcase) |
| **OpenMontage** | Multi-agent open-source video pipeline that analyzes reference reels, plans scenes, and edits complete videos. | [Link](https://github.com/OpenMontageInc/OpenMontage) |
| **MoneyPrinterTurbo** | Open-source tool that generates full short-form videos (script, voiceover, subtitles, music) from a single topic line. | [Link](https://github.com/harry0703/MoneyPrinterTurbo) |
| **video-use** | Tool letting coding agents edit videos by reading word-level timestamped transcripts and building cut lists. | [Link](https://github.com/browser-use/video-use) |
| **claude-video** | Extracts video frames and subtitles so Claude can inspect and analyze video content visually. | [Link](https://github.com/bradautomates/claude-video) |
| **OpenCut** | Lightweight open-source video editor running directly in the web browser. | [Link](https://github.com/opencut-app/opencut) |
| **ArtCraft** | Open-source desktop IDE for 2D compositing and 3D pose/camera staging that renders video across 60+ AI models. | [Link](https://github.com/storytold/artcraft) |
| **Lemo-Opuscar** | Film-style creative direction toolkit designed for Claude Code. | [Link](https://github.com/lemomo-ai/lemo-opuscar) |
| **Manim (Community)** | Open-source Python animation engine for math, algorithm, and technical explainers (pairs well with Claude Code). | [Link](https://github.com/ManimCommunity/manim) |
| **Opus 5.5 Motion Graphic Collection (claudevideo.org)** | Community index showcasing code-rendered motion graphics and prompts created with Claude Opus 5.5. | [Link](https://claudevideo.org/) |
| **awesome-opus5-5-videos** | Curated GitHub collection of notable motion graphic videos and prompts built with Claude Opus 5.5. | [Link](https://github.com/yihui-dev/awesome-opus5-5-videos) |
| **Skillry Motion Graphics Reference** | Reference gallery displaying Opus 5.5 code-rendered AI videos alongside their prompts. | [Link](https://skillry.dev/ai-videos/opus-5-5) |
| **Prompt Motion** | Collection of prompt patterns and visual references for code-driven AI motion graphics. | [Link](https://prompt-motion.com/) |
| **REATIC Font** | Free commercial Korean display font family (9 styles) built specifically for bold titles and motion-graphic stretch effects. | [Link](https://noonnu.cc/) |
| **Voicebox** | Open-source AI voice studio supporting voice cloning and transcription. | [Link](https://github.com/jamiepine/voicebox) |
| **VoiceStudio** | Local-first open-source voice generator with built-in audio recording, trimming, and editing. | [Link](https://github.com/debpalash/VoiceStudio) |
| **Chatterbox (Chatterbox-nano)** | Lightweight open-source text-to-speech (TTS) model by Resemble AI that runs smoothly on laptops. | [Link](https://github.com/resemble-ai/chatterbox) |
| **ACE-Step** | Open-source AI music composition model available on GitHub and Hugging Face. | [Link](https://github.com/ACE-Music/ACE-Step) |
| **Suno** | Popular AI music generation service producing full songs with vocals from lyrics and style prompts. | [Link](https://suno.com/) |
| **Deepgram Nova-3 / ElevenLabs / Cartesia Sonic** | Commercial voice APIs for ultra-fast STT (Deepgram Nova-3), expressive TTS (ElevenLabs v3), and real-time voice (Cartesia Sonic). | [Link](https://deepgram.com/) |
| **ComfyUI** | Leading open-source node-graph GUI and inference engine for building custom image, video, 3D, and audio AI workflows. | [Link](https://github.com/Comfy-Org/ComfyUI) |
| **Meta Segment Anything (SAM)** | Meta's segmentation model for isolating objects and removing backgrounds from images or video via text or clicks. | [Link](https://github.com/facebookresearch/segment-anything) |
| **HiDream** | Open-source high-quality image generation model designed to run on local GPUs. | [Link](https://github.com/HiDream-ai/HiDream-I1) |
| **Compositor** | Ultra-lightweight (~8-10MB) open-source Photoshop alternative for macOS. | [Link](https://github.com/robbietilton/Compositor) |
| **WaterMarks-Remover** | Open-source utility for removing image watermarks and cleaning file metadata. | [Link](https://github.com/guillaumemeyer/watermarks-remover) |
| **TRELLIS.2 (Microsoft)** | Microsoft's open-source 3D asset generator supporting image/text-to-3D and localized material or part editing. | [Link](https://github.com/microsoft/TRELLIS.2) |
| **Modly** | Open-source tool that generates 3D models from images or prompts using a local GPU. | [Link](https://github.com/lightningpixel/modly) |
| **Rodin Gen-2.5 (Hyper3D)** | Commercial 3D generation platform producing detailed meshes and textures from single images or text. | [Link](https://hyper3d.ai/) |
| **text-to-cad** | Open-source CAD generator that turns natural-language descriptions into STEP, STL, 3MF, and GLB 3D parts. | [Link](https://github.com/earthtojake/text-to-cad) |
| **Pascal Editor** | Browser-first open-source 3D architectural editor with native MCP and agent-skill support. | [Link](https://github.com/pascalorg/editor) |
| **Three.js** | Standard JavaScript library for building WebGL and WebGPU 3D scenes in the browser. | [Link](https://github.com/mrdoob/three.js) |
| **Anime.js** | Lightweight MIT-licensed JavaScript library for 2D, SVG, and CSS web animations. | [Link](https://github.com/juliangarnier/anime) |
| **react-force-graph** | React library for interactive 2D, 3D, and VR node-edge graph visualization. | [Link](https://github.com/vasturiano/react-force-graph) |
| **Meta Astryx** | Meta's internal React 19 + StyleX design system featuring a CLI and MCP server so agents query real components without hallucinating. | [Link](https://github.com/meta/astryx) |
| **impeccable** | Design language skill offering polish, bolder, critique, and audit commands to elevate agent-generated UIs. | [Link](https://github.com/pbakaus/impeccable) |
| **taste-skill** | Anti-slop frontend design skill instilling clear visual taste and layout discipline into coding agents. | [Link](https://github.com/Leonxlnx/taste-skill) |
| **ui-ux-pro-max-skill** | Comprehensive UI/UX design intelligence skill packing 50+ styles, palettes, typography pairings, and framework guidelines. | [Link](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| **Nutlope/hallmark** | Design review skill from Together AI that checks fonts, colors, 50 theme candidates, and 8 browser viewports to eliminate AI slop. | [Link](https://github.com/Nutlope/hallmark) |
| **jakubkrehel/skills** | 14 UI craftsmanship skills by design engineer Jakub Krehel covering spacing, typography, color, accessibility, and copy. | [Link](https://github.com/jakubkrehel/skills) |
| **google-labs-code/stitch-skills** | Official Google Labs skills integrating Stitch MCP for cohesive multi-page UI generation. | [Link](https://github.com/google-labs-code/stitch-skills) |
| **diagram-design** | Claude Code skill generating 27 types of clean, self-contained HTML architecture and concept diagrams. | [Link](https://github.com/cathrynlavery/diagram-design) |
| **kill-ai-slop** | Post-processing design skill focused on stripping generic AI visual clichés from generated interfaces. | [Link](https://github.com/yetone/kill-ai-slop) |
| **im-not-ai / humanizer** | Writing polish skill that removes mechanical AI phrasing and translation-like patterns for natural prose. | [Link](https://github.com/blader/humanizer) |
| **ffmpeg-skill** | Local FFmpeg agent skill and MCP server exposing 42 video-editing tools (cutting, subtitles, reframing, loudness) with zero cloud or API keys. | [Link](https://github.com/kajisho5/ffmpeg-skill) |
| **video-shotcraft** | Agent skill for Claude Code and Codex packing 150+ promo-video recipes to capture product sites and render beat-synced Remotion promo videos. | [Link](https://github.com/vincentwei1021/video-shotcraft) |
| **DriveBlox** | Driving video diffusion model that converts driving scenes into code-defined blocks worlds with instance-level memory for consistent rollouts. | [Link](https://minseop-kwak.github.io/DriveBlox/) |
| **VoltAgent/awesome-design-md** | Curated repository documenting design systems and visual guidelines from well-known products as agent-readable DESIGN.md files. | [Link](https://github.com/VoltAgent/awesome-design-md) |
| **Gemini 4 Live & Live Translate** | Google's ultra-low-latency multimodal live voice/video conversation and real-time speech translation models covering 70+ languages. | [Link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/) |
| **ByteDance Seed TTS 3.0** | ByteDance/BytePlus TTS model supporting 100+ languages and 80+ inline audio delivery tags to direct vocal acting, tone, and emotion. | [Link](https://docs.byteplus.com/en/docs/byteplus-voice) |
| **Baidu Unlimited-SVG** | Open-source model by Baidu that reconstructs raster images into clean, scalable vector SVG files. | [Link](https://unlimited-svg.github.io/) |
| **ArtReveal** | 3D generation model creating articulated furniture assets with interactive doors and drawers that actually open and close. | [Link](https://learnsyslab.github.io/artreveal/) |
| **SAFE-Hair** | Strand-level 3D hair reconstruction model generating detailed individual hair strands from portrait photographs. | [Link](https://safe-hair.github.io/) |
| **GaussianDiT** | 3D scene generation model combining Gaussian Splatting and Diffusion Transformers to synthesize complete 3D rooms. | [Link](https://gaussiandit.github.io/) |
| **Sculta (formerly Forma)** | Ultra-light headless 3D modeling engine, CLI, and MCP server written in pure Rust for AI agents, with a declarative pipe language and semantic selectors; also runnable as the sculta-3d WebAssembly npm package (MIT; relicensed from GPL-3.0). | [Link](https://github.com/wrong-nebula/sculta) |
| **OpenDesign** | Local-first open-source collaborative AI design workspace from nexu-io, the makers of OpenGame, for creating motion, prototypes, websites, and videos with agents (Apache-2.0). | [Link](https://github.com/nexu-io/open-design) |
| **Cohere Transcribe 2** | Apache 2.0 2B open-weight speech recognition (ASR) model covering 14 languages including Korean, with 10ms word timestamps, forced alignment, and Verbatim/Clean modes. | [Link](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) |
| **Cohere Transcribe 2 Nano** | Lightweight Apache 2.0 ASR model at 450M parameters (one quarter the size of the original) with 14 languages, timestamps, and fast vLLM throughput of 8,120 RTFx. | [Link](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) |
| **Juice-1** | MagicPath's 27B design model specialized in layout and typography for single-file web and mobile UIs, connecting to coding agents through studio, API, and MCP. | [Link](https://tryjuice.ai/) |
| **FLUX 3.1 Image** | Black Forest Labs' image model unifying text-to-image with mask, bounding-box, and up-to-10-reference-image editing in one model, up to 4K resolution. | [Link](https://bfl.ai/blog/flux-3-1) |
| **Fish Audio S3 Pro** | Low-latency TTS model for real-time voice agents with 40-80ms time to first audio, 68 languages, and context-aware reading of numbers, emails, and addresses (released with Transcribe Stream 2). | [Link](https://fish.audio/blog/fish-audio-s3-pro/) |
| **AutoClip** | Open-source tool (MIT) that splits long videos or YouTube links into highlight shorts locally and generates subtitles, thumbnails, and posting copy, with MCP support. | [Link](https://github.com/zhouxiaoka/autoclip) |
| **Gemini Nano Banana 3** | Google's image model that edits individual objects, splits images into 3-6 RGBA layers, outputs layered SVG with live text, applies exact HEX colors and fonts, and upscales up to 8K. | [Link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) |
| **Real-ESRGAN** | BSD-3-Clause AI upscaler that enlarges low-resolution illustrations and photos 4x or more locally, with portable executables (maintenance paused since August 2024). | [Link](https://github.com/xinntao/Real-ESRGAN) |
| **UI Pattern Atlas** | MIT Korean-first UI/UX dictionary: search 604 patterns and 65 comparisons by name, look, or service, copy React/Tailwind code, and connect its free MCP server (site: ui-pattern-atlas.pages.dev). | [Link](https://github.com/ydj515/ui-pattern-atlas) |
| **Gestalt** | Design orchestration service that acts as creative director and directs coding and asset models to implement web UIs instead of writing code itself (sign up and use via API key; benchmark ranking is the developer's own claim). | [Link](https://gestalt.stream) |
| **Handy** | Free open-source desktop dictation app (macOS, Windows, Linux; MIT) that records speech with a hotkey and types the text completely offline (site: handy.computer). | [Link](https://github.com/cjpais/Handy) |
| **Pocket City** | Claude Code, Codex, and Cursor skill that combines OpenStreetMap data with AI research to build any neighborhood or landmark into an offline, hand-drawn 3D mini map with season and event switching (free for non-commercial use). | [Link](https://april-zhu.com/pocketcity/) |
| **MiniMax H3** | MiniMax's 33B open-weight multimodal video model that takes text, image, video, and audio inputs and generates video with synchronized stereo audio (separate community license). | [Link](https://huggingface.co/MiniMaxAI/MiniMax-H3) |
| **FreeVideo** | Apache-2.0 app that runs MiniMax H3 video and image generation locally on RTX 30-series or newer PCs with 8GB VRAM and 16GB RAM, using Video DeltaNet and int8 optimizations. | [Link](https://github.com/FlashML-org/FreeVideo) |
| **ACE Music v1 Flash** | Open-weight music model tuned for local inference that streams whole songs from a prompt and lyrics faster than they play on your own machine (Apache-2.0; macOS, Windows, Linux). | [Link](https://github.com/ACE-Music/ACE-Music-V1-Flash) |
| **Vidu S3** | Shengshu Technology's open-source real-time 1080p interactive Avatar and video Editing models with inference code (Vidu S3 Community Model License; checkpoints are downloaded separately). | [Link](https://github.com/shengshu-ai/Vidu-S3) |
| **Cinetic** | Skill that has a coding agent produce a product video as editable code, going through script, timing, motion, and music-synced cuts (MIT). | [Link](https://github.com/Leonxlnx/cinetic) |
| **Claude Animated Shorts** | Claude skill that builds animated shorts with 2D characters over 3D backgrounds using Three.js and Remotion (MIT). | [Link](https://github.com/mromidev/claude-animated-shorts) |
| **Popost** | Agent tool that analyzes the layout of videos and card news from 10+ social platforms and remakes them as editable HTML canvas code (custom Popost License). | [Link](https://github.com/PopostAI/popost) |
| **MiniMax-H3 (Comfy-Org)** | Model repo packaged by Comfy-Org so MiniMax H3 runs in local ComfyUI workflows (check the model card for the license). | [Link](https://huggingface.co/Comfy-Org/MiniMax-H3) |
| **MiniMax-H3-GGUF (Unsloth)** | Unsloth GGUF quantization of MiniMax H3 that lets you try the model on 12 GB-class consumer GPUs through memory offloading. | [Link](https://huggingface.co/unsloth/MiniMax-H3-GGUF) |
| **Google DeepMind Lyria 4** | Google DeepMind music model that designs the song structure first and supports 48 kHz full tracks up to 5 minutes, section rewrites, stem swaps, and genre changes. | [Link](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) |
| **Meta Muse Realtime Voice** | Meta real-time voice model supporting 70+ languages (Korean among the focus languages) and 200+ voices, which can hand tasks to a background agent mid-conversation. | [Link](https://research.meta.ai/blog/muse-realtime-voice) |
| **Claude Quick Write & Voice Mode** | Claude voice features: Quick Write dictation at the cursor in the desktop app, a voice mode in up to 50 languages including Korean, and a beta live interpreter on mobile. | [Link](https://claude.com/resources/articles/talk-instead-of-type) |
| **ACE-Step 1.5** | Open-source music model that generates game background music and songs for free on local Mac, AMD, Intel, and CUDA machines (MIT). | [Link](https://github.com/ACE-Music/ACE-Step-1.5) |
| **librosa** | Python audio-analysis library that extracts beat, tempo, and acoustic features as numbers, useful for syncing video cut timing (ISC). | [Link](https://github.com/librosa/librosa) |
| **MCP for Blender** | Community MCP that lets an LLM drive Blender for modeling, materials, lighting, and camera animation; renamed from blender-mcp (unofficial, GPL-3.0). | [Link](https://github.com/ahujasid/mcp-for-blender) |
| **Google GNM** | Commercially usable Apache-2.0 3D parametric human model (GNM Head and Body previews) with a monocular expression-inference stack (Generative aNthropometric Model). | [Link](https://github.com/google/GNM) |
| **React Three Rapier** | Rapier physics-engine wrapper that adds collisions, gravity, and friction to React Three Fiber 3D scenes (MIT). | [Link](https://github.com/pmndrs/react-three-rapier) |
| **MengTo Skills** | Agent skills released by designer MengTo for apps, games, web VFX, and UI (MIT). | [Link](https://github.com/MengTo/Skills) |
| **RhinoMCP** | Open-source bridge that connects Rhino 8 to AI agents such as Claude Code over MCP so they can draw and edit 2D plans and 3D geometry with Python scripts (MIT). | [Link](https://github.com/jingcheng-chen/rhinomcp) |
| **Higgsfield MCP** | Higgsfield's hosted MCP and CLI integration for calling image and video generation models in plain language from Claude, ChatGPT, and Claude Code (Higgsfield account sign-in required). | [Link](https://higgsfield.ai/mcp) |
| **NVIDIA Audio2Face-3D** | NVIDIA's open-source collection of models, SDK, and samples that turns speech audio into ARKit-compatible blendshape lip-sync and facial animation (the SDK is MIT). | [Link](https://github.com/NVIDIA/Audio2Face-3D) |
| **transitions.dev** | Library of 66 web UI motion transitions (51 free) with an agent skill for live edit and undo. No standard license file and some parts are paid, so check usage terms. | [Link](https://github.com/Jakubantalik/transitions.dev) |
| **Open UI (21ar)** | Curated collection of 2,400+ UI interaction videos from 500+ real apps with implementation guides (DESIGN.md); no license stated. Not the same project as the OpenUI generative UI framework by thesysdev. | [Link](https://github.com/21ar/open-ui) |
| **Google DemoLab** | Skills, prompts, and scripts from the Gemini team for building interactive demo sites, including nano-banana-parallax (4K 2.5D parallax pages) plus research, visualization, and design skills (Apache-2.0). | [Link](https://github.com/google-gemini/demolab) |
| **NVIDIA NanoCode2Video (Nanolize)** | NVIDIA Research project where an AI writes Blender and other 3D code, checks its own renders, and fixes them to produce editable 3D video, plus a skill that cuts model cost (Apache-2.0). | [Link](https://github.com/NVlabs/nanolize) |
| **Deep-Live-Cam** | Open-source program that swaps a face in a webcam feed or video in real time from a single photo (code AGPL-3.0; the core InsightFace model is for non-commercial research only). Real people's faces need consent and a deepfake label, and the Ultimate build in the releases tab is a paid sponsor track. | [Link](https://github.com/hacksider/Deep-Live-Cam) |
| **Bloodshot** | Code-first video studio that unifies 3D modeling, path tracing, physics simulation, 2D motion, and sound mixing in Blood code and renders to a single binary (MIT, 0.1.0, early stage). | [Link](https://github.com/anomalyco/bloodshot) |

</details>

<details>
<summary><strong>🎮 Game Dev & Assets (50)</strong> — click to expand</summary>

👉 [Open full category page (`04-game-dev/README.md`)](04-game-dev/README.md)

| Name | Description | URL |
|---|---|---|
| **pixelfx** | MIT-licensed library rendering 244 procedural pixel-art VFX (fire, explosions, ice, lightning) via code into transparent sprite sheets. | [Link](https://github.com/patch-gg/pixelfx) |
| **sprite-gen** | Python CLI and agent skill generating cleanly aligned transparent 2D game sprite sheets and looping animation atlases. | [Link](https://github.com/aldegad/sprite-gen) |
| **PerfectPixel Studio** | Desktop studio app fixing AI sprite artifacts (halo bleed, frame jitter) via chroma-key matting, centroid alignment, and QA loops. | [Link](https://github.com/gykim80/perfectpixel-studio) |
| **Agent Sprite Forge** | Agent skill turning a single master character image into idle, walk, run, and attack sprite sheets plus map tiles. | [Link](https://github.com/0x0funky/agent-sprite-forge) |
| **Codixel** | Claude Code skill converting reference images into pixel-art characters with background removal, quantization, and code-driven animation. | [Link](https://github.com/mankidev/codixel) |
| **Pixelbolt** | Deterministic pixel-art renderer (CLI, web studio, and MCP server) turning JSON recipes into sprites, tiles, and fluid VFX. | [Link](https://github.com/skulitom/Pixelbolt) |
| **Sprite Sheet Diffusion** | Local diffusion model generating consistent 2D character animation frames from a reference image and pose sequence. | [Link](https://github.com/chenganhsieh/Sprite-Sheet-Diffusion) |
| **Game-Dev Agentic Skills** | Structured agent skills and genre blueprints for Godot 4.7+ and Bevy (recommended to install selectively). | [Link](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) |
| **Claude Code Game Studios** | Multi-agent studio framework organizing Claude Code into specialized game-dev roles (design, engineering, QA, production). | [Link](https://github.com/Donchitos/Claude-Code-Game-Studios) |
| **Kenney Assets** | Standard indie game asset library offering CC0 public-domain 2D sprites, tiles, UI, 3D low-poly models, and audio. | [Link](https://kenney.nl/assets) |
| **Higgsfield Playable** | Prototyping platform generating playable browser-game code and assets from text prompts or gameplay reference videos. | [Link](https://higgsfield.ai/playable) |
| **AnyPS5** | Experimental open-source tool re-linking PS5 executables to run natively on Linux and Windows without an emulator. | [Link](https://github.com/boykopovar/AnyPS5) |
| **Quixel Megascans (Fab)** | Complete library of ~23,000 photorealistic 3D scans, surfaces, decals, and foliage available free on Epic Games' Fab. | [Link](https://www.fab.com/sellers/Quixel) |
| **OpenGame** | Open-source game studio that adds web-game templates, automated playtesting, and trailer-rendering MCP tools to 22 local coding agents such as Claude Code, Codex, and Cursor (Apache-2.0, early 0.0.1). | [Link](https://github.com/nexu-io/opengame) |
| **plinkfx** | Open-source library of 303 code-parametrized sound effects (4 takes each, loudness-normalized) with a 3.1 kB web player, WAV/OGG CLI, and 30 ms duplicate suppression (sounds CC0 1.0, code MIT). | [Link](https://github.com/maximilianfeix/plinkfx) |
| **pixelcore** | MIT agent skill that makes lit, shadowed pixel art, looping animations, and playable HTML games from code and a WebGL2 engine alone, with no image or video generation AI. | [Link](https://github.com/xikhar/pixelcore) |
| **Unity MCP** | Open-source MCP bridge that lets AI agents control Unity Editor assets, scenes, scripts, and VFX particles (MIT). | [Link](https://github.com/CoplayDev/unity-mcp) |
| **Godot AI** | Free MCP server and addon that connects the Godot 4.7+ editor to AI coding agents to control scenes, HUDs, and code (MIT). | [Link](https://github.com/hi-godot/godot-ai) |
| **Unity Agent Plugin & Skills** | Official Unity Technologies Unity workflow skills and editor-control plugin for coding agents (Unity Companion License, for Unity-dependent projects). | [Link](https://github.com/Unity-Technologies/skills) |
| **blender-skills** | MCP-based collection of 94 specialist Blender workflow skills, from blockout through rigging and animation to engine export (MIT). | [Link](https://github.com/arjun988/blender-skills) |
| **threejs-skills** | Set of 13 agent skills that help write shader, post-processing, and performance code against the current Three.js API (MIT). | [Link](https://github.com/CloudAI-X/threejs-skills) |
| **threejs-game-skills** | Three.js agent skills for building browser 3D games step by step across gameplay, graphics, UI, and QA (MIT). | [Link](https://github.com/majidmanzarpour/threejs-game-skills) |
| **claude-gamedev-kit** | Claude Code game-dev kit that splits spec writing, design, and build cycles into roles from a single natural-language sentence (MIT). | [Link](https://github.com/dudwns0921/claude-gamedev-kit) |
| **GameFactory-3A** | Game-generation framework spanning planning, images, 3D, motion, audio, and code with UE5, Unity, Godot, and Three.js integration (Apache-2.0). | [Link](https://github.com/OpenDCAI/GameFactory-3A) |
| **video-to-game** | Skill that analyzes a 10-15 second gameplay clip and turns it into a playable web game with fal.ai assets and Three.js code (MIT; requires a paid fal key). | [Link](https://github.com/lovisdotio/video-to-game) |
| **Just Add Z** | Workspace that handles 3D character creation from one photo, rigging, Mixamo motions, and skill effects through Claude chat (MIT). | [Link](https://github.com/lurkar/just-add-z) |
| **raea** | Rust and Bevy engine that renders React/TypeScript code as 3D games and video on a local GPU (FSL-1.1, converts to Apache-2.0 later). | [Link](https://github.com/shinyobjectz/raea) |
| **Motion2MixamoRig** | Open-source pipeline that extracts human motion from ordinary video and retargets it to Adobe Mixamo-rigged 3D characters (Apache-2.0). | [Link](https://github.com/MaxLiu22/Motion2MixamoRig) |
| **2dimg2motion** | Agent skill that turns a static 2D character image into a style-consistent transparent animation sequence and sprite sheet (MIT). | [Link](https://github.com/WU-HAOTIAN34/2dimg2motion) |
| **PixelOE** | Open-source tool that converts illustrations into detailed pixel-art style images using Contrast-Aware Outline Expansion (Apache-2.0). | [Link](https://github.com/KohakuBlueleaf/PixelOE) |
| **pixel-asset-gen** | Tool that batch-generates character, enemy, terrain, and effect pixel sprites plus Godot animations using pure Python math, with no AI model or API key (MIT). | [Link](https://github.com/MozeeB/pixel-asset-gen) |
| **texel-studio** | Pixel-art studio where an AI agent paints cell by cell with brush tools and checks its own work instead of using diffusion, with local Ollama support (custom Texel Studio License). | [Link](https://github.com/EYamanS/texel-studio) |
| **aseprite-mcp (diivi)** | MCP server that lets agents such as Claude Code edit Aseprite canvases, layers, and animations through Lua scripts (MIT). | [Link](https://github.com/diivi/aseprite-mcp) |
| **aseprite-mcp (MalloyTheDev)** | MCP server with 165 tools that drives Aseprite headlessly, including frame comparison, palette compliance, and loop checks (MIT). | [Link](https://github.com/MalloyTheDev/aseprite-mcp) |
| **Pixelorama** | Free open-source pixel-art editor with layers, an animation timeline, onion skinning, tilemaps, and 3D layers (MIT). | [Link](https://github.com/Orama-Interactive/Pixelorama) |
| **nb3-pixel-character-craft** | Agent skill that builds pixel character sheets from CC0 2-bone IK mannequins (8-way isometric, 4-way top-down, side-scroll) and a grid extractor (dual-licensed code and assets). | [Link](https://github.com/cayden970207/nb3-pixel-character-craft) |
| **SpriteCast** | Claude Code plugin that renders 8-direction pixel sprites at exact camera angles from 86 mannequin motions and 253 CC0 effects (MIT). | [Link](https://github.com/Sunghwan0112/spritecast) |
| **Picxel** | Skill that converts reference art into 32, 64, or 128 px transparent PNG pixel assets using a Codex session's image tool and a local grid algorithm (GPL-3.0). | [Link](https://github.com/See-Sol-Lab/Picxel) |
| **pixel-cat** | Offline agent tool that converts images, GIFs, video, and sprite sheets to pixel art locally with no network calls (MIT). | [Link](https://github.com/pyros-projects/pixel-cat) |
| **gorest-2d-animation-spritesheet-generator** | Local workspace that previews 12- or 16-frame sprite sheets as a live walking scene over a background and edits them with Codex (code under MIT). | [Link](https://github.com/NO6KIKO/gorest-2d-animation-spritesheet-generator) |
| **MonoPix** | Free open-source tool that snaps blurry AI-made pixel art to an exact pixel grid in the browser (mono-pix.com) with no install (MIT). | [Link](https://github.com/handsupmin/mono-pix) |
| **Eteru ThreeJS VFX** | Tool that previews 4,800+ procedural 3D VFX in the browser, edits them through 24 local MCP tools, and exports atlases and 3D modules for five engines (Apache-2.0). | [Link](https://github.com/SunneV/Eteru-ThreeJS-VFX) |
| **TsubuNova** | Offline browser 3D VFX editor that combines particles and shaders and exports to Unreal, Unity, Godot, or PNG sheets, with no API key or heavy engine (MIT). | [Link](https://github.com/HarukiExplorer/TsubuNova) |
| **UE-VFX-Skill** | Claude Code and Codex skill that designs and edits Unreal Engine 5 Niagara effects from reference video or sketches (MIT; docs mostly in Chinese). | [Link](https://github.com/DaxingVFX/UE-VFX-Skill) |
| **three.quarks** | General-purpose particle and VFX engine for Three.js with a web editor (quarks.art) and a WebGL/WebGPU batch renderer (MIT). | [Link](https://github.com/Alchemist0823/three.quarks) |
| **GODOT-VFX-LIBRARY** | Library for Godot 4 action games with 35+ particle effects, 17+ shaders, and screen-shake and freeze-frame managers (MIT). | [Link](https://github.com/haowg/GODOT-VFX-LIBRARY) |
| **PixelForge AI** | Studio combining 244 procedural pixelfx pixel VFX, a local MCP brush, and export to Unity, Godot 4, Phaser, and Aseprite (AGPL-3.0). | [Link](https://github.com/Suturobery/pixelforge-ai) |
| **VFXKit Lite** | Free sample effect pack for Godot 4 with three skill effects (slash, hit, lightning) in modern, toon, and PSX styles (itch.io). | [Link](https://guardianhatch.itch.io/vfxkit-lite) |
| **Unreal Engine Skills for Claude Code** | Official Epic Games skill plugin for Claude Code that drives the Unreal Engine 5.8+ built-in MCP server (30+ toolsets) for actor placement, Blueprints, materials, and Niagara VFX (MIT). | [Link](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) |
| **Wet Pixels** | Open-source toolkit and Claude Code/Codex skill that edits and exports 2D pixel sprites without an image-generation AI and adds real-time 3D lighting, weather, and rain reflections in Godot 4.8 (MIT, v0.2.0-alpha.1). Alpha stage, and agent usage fees are separate. | [Link](https://github.com/DeadInternetStudios/wet-pixels) |

</details>

<details>
<summary><strong>📚 Education, Learning & Research (23)</strong> — click to expand</summary>

👉 [Open full category page (`05-education-and-research/README.md`)](05-education-and-research/README.md)

| Name | Description | URL |
|---|---|---|
| **Microsoft AI-For-Beginners** | Microsoft's free 24-lesson introductory AI curriculum covering both PyTorch and TensorFlow. | [Link](https://github.com/microsoft/AI-For-Beginners) |
| **LLM Agent Book (AI-Agent-Book)** | Open-source textbook on AI agent architecture design with 90+ hands-on code examples. | [Link](https://github.com/kyopark2014/llm-agent-book) |
| **500+ AI/ML/DL Projects with Code** | Open learning repository compiling hundreds of hands-on ML, deep learning, vision, NLP, and agent projects. | [Link](https://github.com/ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code) |
| **awesome-llm-apps** | Practical showcase repository with 100+ clone-and-run AI agent and RAG application examples. | [Link](https://github.com/Shubhamsaboo/awesome-llm-apps) |
| **nanochat (Andrej Karpathy)** | Educational open-source project by Andrej Karpathy for training and running a minimal ChatGPT from scratch via a single script. | [Link](https://github.com/karpathy/nanochat) |
| **DeepTutor** | Open-source personal AI tutor that tracks long-term learning history and generates tailored curricula. | [Link](https://github.com/HKUDS/DeepTutor) |
| **OpenMAIC** | Multi-agent AI classroom generating slides, quizzes, simulations, and peer discussions from any topic. | [Link](https://github.com/THU-MAIC/OpenMAIC) |
| **book-to-skill** | Splits technical PDF books into chapter-level agent skills loaded on demand to save tokens (do not redistribute copyrighted books). | [Link](https://github.com/virgiliojr94/book-to-skill) |
| **academic-research-skills** | End-to-end academic research skill pipeline covering literature review, structuring, drafting, and final checks. | [Link](https://github.com/Imbad0202/academic-research-skills) |
| **PaperOrchestra** | Multi-agent pipeline coordinating literature review, plotting, outlining, and drafting for academic papers. | [Link](https://github.com/Ar9av/PaperOrchestra) |
| **Scientific Agent Skills** | 160+ scientific research skills covering biology, chemistry, medicine, physics, and data-analysis tool verification. | [Link](https://github.com/K-Dense-AI/scientific-agent-skills) |
| **System Prompts Leaks Archive** | Educational archive of publicly documented system prompt patterns from major AI assistants. | [Link](https://github.com/LouisShark/chatgpt_system_prompt) |
| **MiniMind** | Educational pure-PyTorch repository for training tiny LLMs from scratch—covering tokenizers, pretraining, SFT, DPO, and RL on consumer GPUs. | [Link](https://github.com/jingyaogong/minimind) |
| **Google DeepMind Formal Papers** | Research repository (Apache 2.0) that auto-formalizes about 27,940 math and computer-science papers in Lean 4, released with the shared PaperLib library. | [Link](https://github.com/google-deepmind/formal-papers) |
| **MedGemma 2** | Google's open-weight healthcare AI model built on Gemma 4 (26B MoE and edge E4B) with EHR tool calling (SQL/FHIR) and evidence citations. | [Link](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) |
| **CellGemma** | Google DeepMind's open biology foundation model trained on 564M+ cell states to predict cell responses to drugs and gene edits. | [Link](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) |
| **Anthropic Formal Math** | Anthropic research repository (Apache-2.0) publishing preliminary Claude-written math and theory papers with Lean 4 proofs; machine checking confirms proof consistency with the formal statement, not peer review. | [Link](https://github.com/anthropics/formal-math) |
| **asd-ste100-skill** | MIT Claude Code skill that applies the ASD-STE100 Simplified Technical English rules to rewrite ambiguous, wordy English docs and agent instructions without losing information. | [Link](https://github.com/danyuchn/asd-ste100-skill) |
| **Game-Anything** | MIT-licensed agent skill and harness from HKUDS that turns any concept you want to learn into an interactive browser game and runs automatic quality checks (ga verify). | [Link](https://github.com/HKUDS/Game-Anything) |
| **OpenAI Math Repository** | OpenAI archive of mathematics research papers and proof attempts (Apache-2.0). | [Link](https://github.com/openai/math) |
| **Rattle** | Anthropic research preview of a Rust-like dependently typed language, the AnTT proof assistant, and an x86-64 formal model (Apache-2.0; README states it is unmaintained and not security-audited, so do not use in production). | [Link](https://github.com/anthropics/rattle) |
| **lm_understand-logs** | Repo with the full experiment logs and reproduction code for MIT CSAIL's Weight-Space Programming study ('LLMs can natively read & write neural network weights'); three licenses are mixed, logs are CC BY 4.0. | [Link](https://github.com/RikiyaT/lm_understand-logs) |
| **prompts.chat** | Open-source prompt platform that grew out of Awesome ChatGPT Prompts, with variable templates, skills, MCP integration, and self-hosting for teams (no standard license file). | [Link](https://github.com/f/prompts.chat) |

</details>

<details>
<summary><strong>🖥️ Local AI, Serving & Infrastructure (77)</strong> — click to expand</summary>

👉 [Open full category page (`06-local-ai-and-infra/README.md`)](06-local-ai-and-infra/README.md)

| Name | Description | URL |
|---|---|---|
| **llama.cpp** | Standard C/C++ inference engine for fast, quantized local LLM execution using the GGUF format. | [Link](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | High-throughput production LLM serving engine powered by PagedAttention. | [Link](https://github.com/vllm-project/vllm) |
| **Strata** | Local inference engine optimized for running ultra-large Mixture-of-Experts (MoE) models on consumer hardware. | [Link](https://github.com/Niko1221/Strata) |
| **Colibri** | C-based tiered MoE inference engine (Apache-2.0) that keeps frequently used experts on the GPU (CUDA, Vulkan) and spills less-used ones to RAM and NVMe SSD. | [Link](https://github.com/JustVugg/colibri) |
| **AirLLM** | Python library loading one model layer at a time to run large LLMs on low-VRAM GPUs. | [Link](https://github.com/lyogavin/airllm) |
| **FreeToken** | Fast local inference engine keeping hot weights on GPU so 8GB NVIDIA Linux laptops can run large local coding models. | [Link](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | Open-source fine-tuning library accelerating local LLM training while cutting GPU memory usage. | [Link](https://github.com/unslothai/unsloth) |
| **Open WebUI** | Self-hosted ChatGPT-style web interface for local and API models with real-time voice conversation support. | [Link](https://github.com/open-webui/open-webui) |
| **OmniRoute** | MIT-licensed open-source LLM gateway routing hundreds of models behind a single unified API endpoint. | [Link](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | Community directory cataloging 34 free-tier LLM providers and 600+ endpoints for personal experimentation. | [Link](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | Ultra-light edge AI suite featuring a 14MB tool-calling model (Needle) and a 22MB single-pass vision/OCR model (Mirage). | [Link](https://github.com/cactus-compute/cactus) |
| **MarkItDown (Microsoft)** | Fast Microsoft utility converting PDF, Word, Excel, and PowerPoint files into clean LLM-friendly Markdown. | [Link](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | IBM's open-source document parsing library with strong accuracy on complex tables and scanned PDFs. | [Link](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | Open-source multilingual OCR engine excelling at scans, tables, flowcharts, and photographed numbers. | [Link](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | Open-source PDF and academic paper OCR tool extracting formulas and tables cleanly into Markdown. | [Link](https://github.com/opendatalab/MinerU) |
| **NVIDIA OpenShell** | Open-source policy-based sandbox from NVIDIA isolating agent file, process, network, and credential access. | [Link](https://github.com/ai-openshell/openshell) |
| **CubeSandbox** | Ultra-lightweight sandbox from Tencent Cloud for safely isolating AI agent code execution. | [Link](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | Lightweight open-source sandbox environment for safe automated agent execution. | [Link](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Developer-focused Arch Linux distribution maintained by Basecamp's Omacom foundation. | [Link](https://github.com/omacom/omarchy) |
| **Hyprland** | Dynamic tiling Wayland compositor for Linux with smooth animations and flexible layouts. | [Link](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | Lightweight open-source Rust alternative to Logitech Options+ for mouse and keyboard configuration. | [Link](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | Open-source C# tool that converts artwork into optical disc data for etching visible images onto CD/DVD/BD-R surfaces. | [Link](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |
| **ggml** | Foundational C/C++ tensor library for machine learning and quantization that powers llama.cpp and local LLM runtimes. | [Link](https://github.com/ggml-org/ggml) |
| **Magpie (yetone/magpie)** | Open-source local gateway pooling multiple AI coding subscriptions (Claude, ChatGPT, Copilot, etc.) with automatic quota fallback. | [Link](https://github.com/yetone/magpie) |
| **SubQ Savant** | Ultra-long-context AI model capable of reading and reasoning over up to 4 million tokens in a single pass. | [Link](https://subq.ai/introducing-subq-savant) |
| **FlashAttention** | Open-source kernel library that tiles attention in on-chip GPU memory (SRAM) to cut the memory I/O bottleneck of exact attention. | [Link](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Open-weight Mixture-of-Experts language model that uses Multi-Head Latent Attention (MLA) to sharply reduce KV cache memory. | [Link](https://github.com/deepseek-ai/DeepSeek-V3) |
| **Qwen4-35B-A3B** | Alibaba Qwen team's Apache 2.0 open-weight, natively multimodal sparse MoE model with a 1M-token context (35B body, 3B active, 20B n-gram embeddings, 2B MTP). | [Link](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Qwen4-35B-A3B-EXL3-16GB** | ExLlamaV3 quantization of Qwen4-35B-A3B at 2.67bpw (12.99GiB) that leaves KV-cache headroom to run on a 16GB VRAM GPU. | [Link](https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB) |
| **Looped-Qwen4-35B-A3B (v2.2)** | 24.4MB Zero-LoRA recurrent-depth adapter (MIT) that freezes the Qwen4-35B-A3B base and loops layers L12-L27 to cut thinking tokens in structured planning and code-fix tasks. | [Link](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) |
| **oMLX** | Apple Silicon-only local LLM inference server (Apache-2.0) with continuous batching and RAM-plus-SSD tiered caching, managed from the macOS menu bar. | [Link](https://github.com/jundot/omlx) |
| **Magnitude** | Rust local inference engine (Apache-2.0) that spreads large MoE weights across GPU, system RAM, and NVMe SSD so open models larger than memory run on ordinary PCs and Macs (speed claims are the vendor's own). | [Link](https://github.com/magnitudedev/magnitude) |
| **Basalt** | Local LLM inference engine (MIT) tuned specifically for NVIDIA Blackwell GPUs (RTX 50 series, DGX Spark); benchmark figures are the author's own. | [Link](https://github.com/jesdga95/basalt) |
| **CrossDesk** | Lightweight cross-platform open-source remote desktop (GPL-3.0) with WebRTC direct streaming and a web browser client; check which relay server it uses before deploying on internal networks. | [Link](https://github.com/kunkundi/crossdesk) |
| **Project Maya** | MIT local inference package running very large MoE models on anything from one 8GB GPU up to 16 GPUs, with its own quantization tiers and a web dashboard. | [Link](https://github.com/mw00/project-maya) |
| **DwarfStar (ds4)** | Local inference engine written in C by Redis creator antirez, focused on DeepSeek V4 and GLM-5 (Metal, CUDA, ROCm, and two-Mac RDMA; MIT). | [Link](https://github.com/antirez/ds4) |
| **TensorFold** | Apache-2.0 inference engine shipped as a single Zig binary (no Python or MLX) with Metal, CUDA, and ROCm kernels and exact speculative decoding. | [Link](https://github.com/ashhart/TensorFold) |
| **Qwen4-35B-A3B GSQ-RCO GGUF** | Apache-2.0 model repo where ISTA-DASLab compresses Qwen4-35B-A3B to 2.75-4.50-bit GGUF with non-uniform GSQ and RCO quantization, plus BF16 n-gram SSD offloading. | [Link](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **GSQ (Gumbel-Softmax Quantization)** | Apache-2.0 post-training quantization toolkit that jointly learns per-coordinate grid assignments and group scales to cut accuracy loss at 1-3 bits, compatible with INT kernels and GGUF K-Quants. | [Link](https://github.com/IST-DASLab/GSQ) |
| **RCO (Riemannian Constrained Optimization)** | Apache-2.0 optimization tool that allocates quantization bits and pruning per tensor by sensitivity while meeting an exact target file-size budget. | [Link](https://github.com/IST-DASLab/RCO) |
| **Unsloth Qwen4-35B-A3B GGUF** | Unsloth's GGUF quantizations of Qwen4-35B-A3B for local inference (Apache-2.0, 36M+ Hugging Face downloads). | [Link](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **loopedqwen** | Repo with the code, benchmark evidence, and reproduction steps for the Looped Qwen4 experiment that re-runs middle layers of Qwen4-35B-A3B (MIT; the repo description still carries the earlier Qwen3.8 MLX experiment name). | [Link](https://github.com/jasontitus/loopedqwen) |
| **Amazon Ergo** | Amazon FMR's open-weight MoE model for software engineering and agentic work (1.1T parameters, 55B active, 1M-token context; MXFP4 is about 626GB under a custom license, so personal local use is impractical). | [Link](https://huggingface.co/Amazon-FMR/Ergo) |
| **Amperite** | MIT-licensed local LLM engine porting the Blackwell-only Basalt inference engine to NVIDIA Ampere (sm_86: RTX 3060-3090 Ti, A2000-A6000), with .basalt packs and a multi-GPU peer mode. | [Link](https://github.com/Artiik373/amperite) |
| **Basalt-Ada** | MIT-licensed community fork of jesdga95/basalt that adds NVIDIA Ada Lovelace (RTX 40 series) support to the local LLM engine. | [Link](https://github.com/ilfarpro/basalt-ada) |
| **Bitcoin Core** | Reference full-node, wallet, and RPC implementation of the Bitcoin network in C++ (MIT). Not an AI project; included because it trended weekly: CVE-2026-117348 was patched in v30.5, v31.3, and v32.1, so node operators should update. | [Link](https://github.com/bitcoin/bitcoin) |
| **Daytona** | Cloud service with isolated sandboxes for running AI-generated code (Linux, Windows, macOS; per-second billing). The open-source repo daytonaio/daytona has been unmaintained since June 2026. | [Link](https://www.daytona.io) |
| **E2B** | Open-source infrastructure that gives AI agents secure cloud sandboxes (microVMs) (Apache-2.0; site: e2b.dev). | [Link](https://github.com/e2b-dev/E2B) |
| **Modal** | Serverless cloud platform that offers GPU inference together with isolated sandboxes for agents (sign-up required, paid). | [Link](https://modal.com) |
| **Cloudflare Containers & Sandbox SDK** | Cloudflare sandboxes that run agent code in isolated Linux containers (active-CPU billing that excludes idle wait time, and secret injection at the network layer). | [Link](https://developers.cloudflare.com/containers/) |
| **Vercel Sandbox** | Vercel's sandbox service that runs code in isolation on Firecracker microVMs (Seoul region supported). | [Link](https://vercel.com/docs/vercel-sandbox) |
| **Amazon Bedrock AgentCore** | AWS managed agent runtime with Firecracker microVM isolation, snapshot restore, scale-to-zero when idle, and an MCP gateway. | [Link](https://aws.amazon.com/bedrock/agentcore/) |
| **MFlashKV** | MiniMax's open-source engine that lets GPU/NPU accelerator kernels read and write 4 KiB KV-cache blocks on NVMe SSDs directly, bypassing the CPU (MIT; the write example overwrites SSD contents, so use a dedicated SSD). | [Link](https://github.com/MiniMax-AI/MFlashKV) |
| **MiniMax M4** | Open-weight multimodal MoE model (2.74T total, 66B active parameters, 1M-token context) combining MSA2 sparse attention with MFlashKV SSD offloading. The technical report is out, but the weights are not released yet (announced as coming soon). | [Link](https://github.com/MiniMax-AI/MiniMax-M4) |
| **Locally Uncensored** | Open-source local AI studio that puts chat, image and video generation, and a coding agent in one desktop app (AGPL-3.0; Windows and Linux; no Docker needed). | [Link](https://github.com/PurpleDoubleD/locally-uncensored) |
| **Gemini Helium** | Efficient Google DeepMind model released 2026-12-18 with a 1M context and API pricing of $1.50 input / $7.50 output per million tokens; the xhigh setting produces many output tokens. | [Link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) |
| **OpenAI GPT-6.3 Astra** | OpenAI flagship multimodal reasoning model released 2026-12-11 with native audio and video and 24-hour sustained reasoning; API pricing is $8 / $40 per million tokens. | [Link](https://openai.com/index/introducing-gpt-6-3-astra/) |
| **Gemini Decision 2** | Gemini model that skips long text generation and returns only decision probabilities and confidence scores for fast bulk document judgments (output tokens $0). | [Link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) |
| **Thinking Machines Inkling 2 Mini** | Looped-transformer local multimodal model of 26.4B parameters (3.4B-5.4B active) released by Thinking Machines Lab under Apache-2.0. | [Link](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| **Sabi Noema 1.5** | Apache-2.0 coding and agent model that applies LoopRes (R=2) to Qwen3.8-27B (16 GB GGUF provided; needs a dedicated loop-inference patch). | [Link](https://huggingface.co/sabicap/sabi-noema-1.5) |
| **Z.ai GLM-5.4** | 754B-parameter (about 32B active) multimodal MoE open-weight model that repeats 28 of its 78 middle layers twice for an effective 106-layer depth (custom license). | [Link](https://huggingface.co/zai-org/GLM-5.4) |
| **Mistral NemoChonk Nano 95B-A7B Preview** | Nano (95B, 7B active) of a 1M-context multimodal MoE preview family trained with NVIDIA, aimed at single-GPU use; a larger Flash (422B) model was announced alongside (Mistral 5 Ecosystem Open-Weight License). | [Link](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| **Tencent Hy4.1 Flash** | 220B-parameter (about 12B active) 1M-context multimodal MoE model that scored 74.9% on OSWorld 2.1 (Tencent Hy License). | [Link](https://huggingface.co/tencent/Hy4.1-flash) |
| **Muse Glimmer 1.5 30B** | 30B dense multimodal model with 1M context for local agent and coding use, released by Meta Superintelligence Labs under Apache-2.0. | [Link](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) |
| **muse-inference** | Apache-2.0 local inference runtime released by Meta to run the Muse model family (Glimmer 1.5 and others) on Apple Silicon, NVIDIA CUDA, and AMD ROCm. | [Link](https://github.com/meta-models/muse-inference) |
| **Qwen4-35B-A3B Multilingual-Fix LoRA** | 17.67 MiB community LoRA that applies 37 ridge-regression language detectors to the final output layer, with no extra training, to cut stray Chinese and foreign characters in Qwen4-35B-A3B (Apache-2.0). | [Link](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) |
| **Splash** | Local inference engine for Apple Silicon (M3 or newer, macOS 26.4+) that combines custom Metal kernels, DFlash 2 speculative decoding, and SSD memory streaming (Apache-2.0). | [Link](https://github.com/incoai/splash) |
| **MemT-1.0** | Official code that attaches a fixed-size Native Memory Block and Mixture-of-Storage (MoS) beside transformer layers to keep a memory state independent of conversation length (PolyForm Noncommercial 1.0.0, non-commercial only). | [Link](https://github.com/MemTensor/MemT-1.0) |
| **MemT-1.0-Nano** | MemT-1.0 small-model weights built on a Qwen3.6 backbone (about 70 GB, Apache-2.0). | [Link](https://huggingface.co/MemTensor/MemT-1.0-Nano) |
| **MemT-1.0-Flash** | MemT-1.0 mid-size model weights built on a DeepSeek-V4-Flash backbone (MIT). | [Link](https://huggingface.co/MemTensor/MemT-1.0-Flash) |
| **MemT-1.0-Pro** | MemT-1.0 large-model weights built with NVIDIA on a Nemotron 3 Ultra backbone (custom license). | [Link](https://huggingface.co/MemTensor/MemT-1.0-Pro) |
| **Cloudflare Sandbox SDK** | Official SDK that starts isolated, Firecracker microVM-based code-execution environments on Cloudflare Workers and Durable Objects (Apache-2.0). | [Link](https://github.com/cloudflare/sandbox-sdk) |
| **Argus** | Rust and GPUI-based Windows task manager with 30-day resource history and file-lock tracking (AGPL-3.0). | [Link](https://github.com/Ray-lea/Argus) |
| **Arke** | Fast Windows file explorer built with Rust and GPUI (Linux beta available, AGPL-3.0). | [Link](https://github.com/Koimsurai/Arke) |
| **TailRemote** | Tool that offers browser-based remote desktop over Tailscale or LAN through a 0.5 MB native host (AGPL-3.0). | [Link](https://github.com/LewisOrton/tailremote) |
| **iDroid** | Experimental project that runs iOS and other software natively from a regular Android app, without rooting or emulation (GPL-3.0). | [Link](https://github.com/tiann/iDroid) |
| **Anthropic sandbox-runtime (srt)** | Lightweight sandbox that wraps a command with srt to limit an AI agent's or MCP server's file writes and network domains using OS isolation (macOS Seatbelt, Linux Bubblewrap) without Docker (Apache-2.0, beta research preview). File reads are allowed everywhere by default, so block paths like ~/.ssh and .env with denyRead. | [Link](https://github.com/anthropics/sandbox-runtime) |

</details>

<details>
<summary><strong>🛡️ Security, Reverse Engineering & OSINT (14)</strong> — click to expand</summary>

👉 [Open full category page (`07-security-and-osint/README.md`)](07-security-and-osint/README.md)

| Name | Description | URL |
|---|---|---|
| **openai/codex-security** | Official OpenAI AppSec CLI and SDK that builds threat models, verifies vulnerabilities in sandboxes, and proposes patches. | [Link](https://github.com/openai/codex-security) |
| **Cloudflare security-audit-skill** | Open-source multi-stage security audit skill from Cloudflare turning coding agents into consistent security reviewers. | [Link](https://github.com/cloudflare/security-audit-skill) |
| **NVIDIA SkillSpector** | Security scanner from NVIDIA that inspects third-party agent skills for hidden malware and prompt injection. | [Link](https://github.com/NVIDIA/SkillSpector) |
| **Claude-BugHunter** | Bug bounty and penetration-testing workflow skills (use strictly on owned or written-authorized targets). | [Link](https://github.com/elementalsouls/Claude-BugHunter) |
| **Craft Anything** | Rust-based MCP and CLI engine performing clean-room (Study→Build→Check) software analysis and reconstruction (respect copyright/ToS). | [Link](https://github.com/storytold/craft-anything) |
| **REA (Reverse Engineer Anything)** | Local-first MCP tool and skill for analyzing binaries, apps, and websites (verify legal and license scope). | [Link](https://github.com/morluto/rea) |
| **reverse-skill** | Single-router skill collection unifying 20+ reverse-engineering and pentesting workflows for IDA and Ghidra. | [Link](https://github.com/zhaoxuya520/reverse-skill) |
| **Ghidra** | Open-source software reverse-engineering framework developed by the NSA. | [Link](https://github.com/NationalSecurityAgency/ghidra) |
| **Sherlock** | Open-source OSINT tool that checks username availability across 400+ websites. | [Link](https://github.com/sherlock-project/sherlock) |
| **Holehe** | OSINT security-check CLI verifying which online services an email address is registered on. | [Link](https://github.com/megadose/holehe) |
| **authentik** | Self-hosted open-source identity provider supporting SSO, OAuth2, SAML, and LDAP. | [Link](https://github.com/goauthentik/authentik) |
| **Heretic** | Research tool for adjusting refusal, sycophancy, and slop in open-weight models without retraining (AGPL-3.0; the repository is archived and read-only as of December 2026, so no further updates; use responsibly). | [Link](https://github.com/p-e-w/heretic) |
| **Infisical** | Open-source secrets management platform for API keys, passwords, and certificates, with an intermediary vault for AI agents that tracks tokens and cost (core MIT Expat, enterprise features under ee/). | [Link](https://github.com/Infisical/infisical) |
| **Decepticon** | Apache-2.0 autonomous red-team agent framework for penetration-testing exercises. For authorized testing only: use it only on systems whose owner has given written permission. | [Link](https://github.com/BitterSecurity/Decepticon) |

</details>

## 📝 Related Blog & Data Schema

- **Companion Blog Hub (Korean):** [AI Skills, Tools & Apps Hub (hellollama)](https://godstale.mycafe24.com/?p=1115) — In-depth guides, benchmarks, and setup walkthroughs synchronized with this repository.
- **Changelog:** [`CHANGELOG.md`](CHANGELOG.md) — Release notes and version history.
- **Single Source of Truth:** [`data/tools.json`](data/tools.json) (`name`, `description`, `description_en`, `url`)
- **Auto-generation:** Run `python scripts/build_docs.py` to regenerate all English (`README.md`) and Korean (`README.ko.md`) pages plus `docs/tools.json`.
