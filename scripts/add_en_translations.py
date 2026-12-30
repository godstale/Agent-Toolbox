#!/usr/bin/env python3
"""Merge English translations into data/tools.json and verify 100% coverage."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "tools.json"

TRENDS_EN = [
    (
        "Three Checks Before Switching On an Agent Tool: Access, Data Egress & License (srt, NOCA, Anarlog, MLflow)",
        "This week's GitHub trending list shows the same pre-flight checks for agent tools. Anthropic srt (Apache-2.0, beta) blocks file writes and network access but allows reads everywhere by default, so you must set denyRead yourself, and NVIDIA NOCA (v0.0.2) uses the logged-in account's rights on the target machine, so attach it to a blank virtual machine. Anarlog can send meeting content out if only one of its transcription and summary models is local, MLflow ships with anonymous telemetry on, and the Deep-Live-Cam model is for non-commercial research only.",
    ),
    (
        "MCP Bridges Spread to 3D, CAD & Game Engines: Epic's Official Unreal Plugin, Blender MCP & RhinoMCP",
        "MCP bridges that let coding agents operate 3D, CAD, and game engine software directly are multiplying. Epic Games built an MCP server into Unreal Engine 5.8+ and published an official Claude Code skill plugin (MIT), and in architecture RhinoMCP (MIT) draws plans inside Rhino 8. Blender MCP is a community project (GPL-3.0), Rhino and Unreal need setup first, and architectural drawings still need a professional to check code and permit rules.",
    ),
    (
        "Looped Transformers Reach Open Weights: Inkling 2 Mini, Sabi Noema 1.5 & GLM-5.4",
        "Looped transformers, which pass some middle layers through the model several times to add compute depth without adding parameters, are now showing up in open-weight models. Inkling 2 Mini repeats 12 of its 24 layers three times for a 48-layer effect (Apache-2.0), Sabi Noema 1.5 applies LoopRes (R=2) to Qwen3.8-27B, and GLM-5.4 repeats 28 of its 78 layers twice for a 106-layer depth. Standard inference engines can skip the repeated pass and need a patch, GLM-5.4 is about 780 GB under a custom license, and the benchmark figures are the developers' own measurements.",
    ),
    (
        "Computer-Use Agent Race: Gemini (Mac) & Skydive vs Freefall, DeskDive & NOCA",
        "Computer-use agents that look at the screen and operate apps with mouse and keyboard are arriving at once from commercial and open-source sides. Google made its Mac feature free for personal accounts in four countries including Korea on December 15 (English only for now), while OpenAI Skydive is limited to paid plans. The open-source alternatives Freefall (MIT), DeskDive (single Rust binary), and NVIDIA NOCA (three-layer isolation, early v0.0.2) have unsigned installers or are experimental, so download Freefall only from official releases to avoid impostor sites and run NOCA only inside an isolated virtual machine.",
    ),
]

CAT_SUMMARY_EN = {
    "01-coding-and-dev": "Coding agent skills, multi-agent orchestration & harnesses, code review & knowledge graphs, browser/desktop automation, and dev CLIs",
    "02-productivity-and-business": "Office & document automation, agent memory & wikis, meeting notes, web research, marketing/SEO, personal finance, and smart home",
    "03-media-and-creative": "AI video & motion graphics, voice (TTS/STT) & music, image/3D/CAD generation, web graphics, and anti-slop UI/UX design skills",
    "04-game-dev": "Godot & Bevy agent skills, 2D sprite sheet & pixel-art animation generators, pixel VFX libraries, and free game assets",
    "05-education-and-research": "Open AI curricula, personal AI tutors & classrooms, academic paper & scientific research pipelines, and prompt references",
    "06-local-ai-and-infra": "Local LLM inference & fine-tuning engines, LLM gateways, ultra-light edge models, document parsing/OCR, and agent sandboxes",
    "07-security-and-osint": "Security audit skills & CLIs, skill malware scanners, reverse engineering & clean-room analysis, OSINT, and self-hosted auth",
}

SUBCAT_EN = {
    "코딩 에이전트 스킬": "Coding Agent Skills",
    "플랫폼·프레임워크 공식 스킬": "Official Platform & Framework Skills",
    "멀티 에이전트 오케스트레이션 & 하네스": "Multi-Agent Orchestration & Harnesses",
    "코드 리뷰 · 분석 · 지식 그래프": "Code Review, Analysis & Knowledge Graphs",
    "브라우저 · 데스크톱 제어 & 테스트": "Browser, Desktop Automation & Testing",
    "터미널 · IDE · 개발 유틸리티": "Terminals, IDEs & Dev Utilities",
    "백엔드 · DB · 인프라 개발 도구": "Backend, Database & Infra Dev Tools",
    "MCP · API · 레퍼런스 모음": "MCP, APIs & Reference Collections",
    "시스템 · 컴파일러 · 핵심 라이브러리": "Systems, Compilers & Core Libraries",
    "문서 · 오피스 & 개인 생산성": "Documents, Office & Personal Productivity",
    "에이전트 메모리 · 위키 & 컨텍스트": "Agent Memory, Wikis & Context",
    "웹 수집 · 리서치 & 자동화": "Web Scraping, Research & Automation",
    "마케팅 · SEO · 직무별 비즈니스": "Marketing, SEO & Business Workflows",
    "금융 · 가계부 & 데이터 분석": "Finance, Budgeting & Data Analysis",
    "협업 · 일상 & 스마트홈": "Collaboration, Daily Life & Smart Home",
    "영상 제작 · 편집 & 모션그래픽": "Video Production, Editing & Motion Graphics",
    "음성(TTS/STT) · 오디오 & 음악": "Voice (TTS/STT), Audio & Music",
    "이미지 · 3D · CAD & 웹 그래픽스": "Image, 3D, CAD & Web Graphics",
    "UI/UX 디자인 스킬 & Anti-Slop": "UI/UX Design Skills & Anti-Slop",
    "픽셀 이펙트 & 스프라이트 생성": "Pixel VFX & Sprite Generation",
    "게임 엔진 스킬 & 스튜디오 오케스트레이션": "Game Engine Skills & Studio Orchestration",
    "무료 에셋 & 플레이어블 프로토타이핑": "Free Assets & Playable Prototyping",
    "오픈 커리큘럼 & 학습 프로젝트": "Open Curricula & Hands-On Projects",
    "AI 튜터 · 교실 & 학습 보조 스킬": "AI Tutors, Classrooms & Learning Skills",
    "학술 논문 & 과학 연구 파이프라인": "Academic Paper & Scientific Research Pipelines",
    "프롬프트 참고 자료": "Prompt References",
    "로컬 LLM 추론 & 파인튜닝 엔진": "Local LLM Inference & Fine-Tuning Engines",
    "LLM 게이트웨이 & 초경량 모델": "LLM Gateways & Ultra-Light Edge Models",
    "문서 파싱 & OCR": "Document Parsing & OCR",
    "에이전트 샌드박스 & OS 유틸리티": "Agent Sandboxes & OS Utilities",
    "보안 감사 · 취약점 점검 & 스킬 스캐너": "Security Audits, Vulnerability Checks & Skill Scanners",
    "리버스 엔지니어링 & 클린룸 분석": "Reverse Engineering & Clean-Room Analysis",
    "OSINT · 계정 보안 & 통합 인증": "OSINT, Account Checks & Self-Hosted Auth",
}

NAME_EN = {
    "Matt Pocock Skills (Grill-me 포함)": "Matt Pocock Skills (incl. Grill-me)",
    "anthropics/skills (Skill Creator 포함)": "anthropics/skills (incl. Skill Creator)",
    "Trail-code (구 Graft)": "Trail-code (formerly Graft)",
    "Sculta (구 Forma)": "Sculta (formerly Forma)",
    "리틱체 (REATIC Font)": "REATIC Font",
}

DESC_EN = {
    "Superpowers": "Structured coding workflow skills covering spec verification, planning, TDD, and two-stage code review (pick only the sub-skills you need).",
    "Matt Pocock Skills (Grill-me 포함)": "Practical AI coding skills by Matt Pocock, including interview-style design critique (Grill-me) and session retrospectives (/retro).",
    "addyosmani/agent-skills": "Production-grade coding agent skills by Addy Osmani covering spec, plan, build, test, review, simplify, and ship stages.",
    "pstack (Lauren Tan)": "Practical coding agent plugin and skill suite by Lauren Tan for structured implementation and verification loops.",
    "Andrej Karpathy Skills": "Coding efficiency skills inspired by Andrej Karpathy to prevent code bloat and unnecessary edits to surrounding files.",
    "Ponytail": "Concise senior-developer style coding skill focused on saving tokens and avoiding over-engineered code.",
    "unclebob/ub-mode": "Agent skill applying Robert C. Martin's (Uncle Bob) Clean Code discipline and TDD workflow.",
    "GoogleChrome/modern-web-guidance-src": "Official Google Chrome skill and CLI guiding coding agents to use modern HTML, CSS, native browser APIs, and Baseline standards.",
    "anthropics/skills (Skill Creator 포함)": "Official Anthropic agent skills repository, including document workflows (pptx, xlsx) and Skill Creator for building and evaluating skills.",
    "Supabase Agent Skills": "Official skills teaching coding agents how to manage Supabase databases, authentication, and migrations.",
    "Vercel Agent Skills": "Official Vercel Labs skills for Next.js, React Server Components, and deployment best practices.",
    "Google Cloud Skills (google/skills)": "Official Google repository packing 100+ agent skills for working with Google Cloud Platform (GCP) services.",
    "android/skills": "Official Google agent skills for Android development including CameraX and Jetpack Compose.",
    "affaan-m/ECC (Everything Claude Code)": "Large-scale agent harness bundling specialized sub-agents (planning, review, security), hooks, and hundreds of workflow skills.",
    "Paseo": "Multi-agent workspace running Claude Code, Codex, and other agents in parallel isolated Git worktrees with web and mobile control.",
    "Worktrunk": "CLI tool that assigns separate Git worktree folders to parallel coding agents and merges results cleanly.",
    "OpenRig": "Agent orchestration framework separating responsibilities between lead and worker agents.",
    "ruflo": "Multi-agent orchestration layer built on top of Claude Code and Codex.",
    "DeepSeek Harness / DSH Desktop": "Plugin-based execution harness unifying models, tools, skills, and run histories for AI agents.",
    "Google Research Harness²": "Research repository exploring self-improving agent execution harnesses through automated experimentation.",
    "GSD (Get Sh*t Done)": "Spec-driven AI development framework designed to keep context windows clean and focused.",
    "Agency Agents": "Desktop app and CLI for browsing and installing specialized developer, architect, and domain agent personas.",
    "codex-plugin-cc": "Plugin that lets you invoke OpenAI Codex directly from inside a Claude Code session for reviews or sub-tasks.",
    "t3code": "Web, desktop, and mobile control interface for running your local Claude Code, Codex, or Cursor sessions remotely.",
    "OpenMausBot": "Open-source local desktop app managing Claude, Codex, and other CLI agents inside a messaging-style interface with permission controls.",
    "Nodeterm": "Infinite-canvas desktop app displaying multiple AI agent terminals as visual nodes for at-a-glance monitoring.",
    "Hermes Agent": "Open-source local AI agent and bot-mode execution framework by Nous Research.",
    "codebase-memory-mcp": "Local MCP server that indexes an entire codebase into an offline Tree-sitter knowledge graph to drastically cut search tokens.",
    "Trail-code (구 Graft)": "Self-learning local context layer that builds function call maps and reports change blast radius on every prompt.",
    "code-review-graph": "Builds a repository dependency graph so AI reviewers only read the files relevant to a change.",
    "open-code-review": "Code review tool from Alibaba separating deterministic rule matching from LLM-based contextual judgment.",
    "plannotator": "Browser UI for reviewing agent plans and diffs with inline comments and sending structured feedback back in one pass.",
    "Understand-Anything": "Multi-agent plugin combining Tree-sitter analysis and interactive web dashboards to map large codebases.",
    "Graphify": "Lightweight CLI and skill converting code, docs, and PDFs into a queryable local Tree-sitter knowledge graph.",
    "Archify": "Converts codebases or system descriptions into clear architecture diagrams automatically.",
    "NVIDIA SkillEvaluator": "Multi-tier open-source framework from NVIDIA to validate agent skills (SKILL.md) for schema, security, and behavioral lift.",
    "chrome-devtools-mcp": "Official Google MCP server letting agents open real Chrome DevTools to inspect network, console, and performance.",
    "vercel-labs/agent-desktop": "Open-source Rust CLI and skill letting agents operate macOS, Windows, and Linux desktop apps via OS accessibility trees.",
    "vercel-labs/agent-browser": "Minimal CLI enabling AI agents to navigate and interact with web browsers through shell commands.",
    "browser-use": "Open-source Python framework enabling LLM agents to autonomously click, type, and navigate web pages.",
    "Playwright": "Microsoft's open-source cross-browser automation and end-to-end UI testing framework.",
    "tester-army/e2e": "End-to-end testing framework that lets you mix natural-language test steps with standard code assertions.",
    "Google ARTEMIS": "Google's UI testing agent that automatically drives and tests Android apps from natural-language instructions.",
    "CLI-Anything": "Skill and wrapper toolkit that exposes GUI programs and general software as agent-friendly CLI commands.",
    "JetBrains Thinkrail": "Lightweight desktop AI coding tool from JetBrains Incubator with the open-source pi coding agent built in.",
    "Open Interpreter": "Open-source terminal coding agent that lets local and open-weight models write and execute code directly.",
    "Ghostty": "Fast, lightweight, GPU-accelerated native terminal emulator for macOS and Linux.",
    "Expo Exact": "AI-friendly, Rust-backed cross-platform runtime by Expo for building web, macOS, iOS, and Linux apps without React.",
    "drawDB": "Browser-based open-source database ERD editor and SQL generator requiring zero setup.",
    "Appwrite": "Open-source Backend-as-a-Service (BaaS) providing auth, databases, storage, functions, and hosting in one stack.",
    "Floci": "Lightweight local cloud emulator for running AWS-shaped services (S3, etc.) locally with zero cloud account or paid gates.",
    "Arcane": "Clean, self-hosted web UI for managing Docker containers, volumes, networks, and Compose stacks.",
    "Coder": "Self-hosted platform provisioning isolated remote dev environments for developers and AI agents via Docker and Terraform.",
    "Supabase CLI": "Official command-line tool for managing Supabase database migrations, Edge Functions, and local stacks.",
    "Vercel CLI": "Official CLI for controlling deployments, previews, and environment variables directly from agent loops.",
    "GitHub CLI (gh)": "Official GitHub CLI for managing issues, pull requests, Actions workflows, and releases from the terminal.",
    "Google MCP Toolbox (genai-toolbox)": "Open-source MCP server toolbox by Google for connecting AI agents to databases and cloud services.",
    "awesome-mcp-servers": "Curated community directory of Model Context Protocol (MCP) servers organized by use case.",
    "public-apis": "Essential developer bookmark listing free public APIs across dozens of categories.",
    "claude-quickstarts": "Official starter templates from Anthropic for rapidly building Claude API and agent projects.",
    "claude-code-tips": "Community guide compiling practical tips and workflow tricks for getting more out of Claude Code.",
    "RAD Debugger": "Native multi-process debugger open-sourced by Epic Games (Windows, with early Linux support).",
    "LLVM Project": "Modular compiler and toolchain infrastructure powering Rust, Swift, Clang, and modern code optimization.",
    "{fmt}": "Modern open-source C++ text formatting library offering fast, safe, Python-like syntax.",
    "Modular Mojo": "High-performance programming language combining Python-friendly syntax with systems-level speed for AI.",
    "OfficeCLI": "Single-binary CLI for automating Word, Excel, and PowerPoint edits without installing Microsoft Office.",
    "Taskwarrior": "Lightweight, fast open-source command-line task and issue tracker.",
    "Obsidian": "Markdown-based personal knowledge app widely paired with Claude Code for local personal-assistant wikis.",
    "Meetily": "Local-first open-source AI meeting assistant providing real-time transcription, speaker diarization, and summaries without cloud upload.",
    "i-have-adhd": "Response-style skill that forces AI agents to lead with the conclusion instead of burying answers under long preambles.",
    "claude-mem": "Summarizes session work and restores only relevant context in future sessions to mitigate context loss.",
    "OpenViking": "Dedicated context database designed for AI agents to store and retrieve long-term memory systematically.",
    "Hindsight": "Memory system that records past agent sessions and reflections to inform future decisions.",
    "context-mode": "Utility that prevents coding agents from quickly exhausting their context window with verbose tool output.",
    "WeKnora": "Open-source Tencent platform that turns internal documents into an interlinked wiki maintained by agents.",
    "Semantica": "Graph-based memory infrastructure allowing AI agents to recall context while tracking source provenance.",
    "NVIDIA Auto-Ontology": "Open-source framework that compiles database schemas and business terms into an ontology for reliable natural-language Text-to-SQL.",
    "Agent-Reach": "Multi-platform web reader letting agents fetch content from X (Twitter), Reddit, YouTube, and web pages without paid APIs.",
    "Firecrawl": "Agent-oriented web scraping and crawling tool converting websites into clean LLM-ready markdown and structured data.",
    "Scrapling": "Adaptive Python web crawler that relocates target elements when page structures change (MCP supported; follow site terms).",
    "last30days-skill": "Research skill that gathers the past 30 days of discussions across Reddit, X, YouTube, and Hacker News into a single summary.",
    "NotebookLM Skill (NotebookLM-PI)": "Skill integrating Google NotebookLM research workflows directly into the Claude Code terminal.",
    "marketingskills": "Collection of 50+ agent skills for marketers covering CRO, copywriting, and SEO.",
    "claude-seo": "SEO and GEO (Generative Engine Optimization) audit plugin for Claude Code covering technical SEO, schema, and exposure checks.",
    "open-seo": "Open-source automated website SEO auditing tool.",
    "anthropics/knowledge-work-plugins": "Official Anthropic plugins supporting non-engineering roles such as sales, legal, and operations.",
    "anthropics/financial-services": "Official Anthropic agent suite tailored for investment banking and asset management workflows.",
    "Sure (we-promise/sure)": "Self-hosted open-source personal finance and budgeting web app (community continuation of Maybe Finance).",
    "daily_stock_analysis": "Automated pipeline collecting stock quotes and news for LLM-generated reports sent via email or messenger (educational reference only).",
    "Vibe-Trading": "Open-source personal trading agent framework supporting natural-language strategy design, backtesting, and simulation.",
    "Kronos": "Research model trained on financial charts to forecast price movements (not intended for live trading).",
    "Google TimesFM": "Pretrained foundation model from Google Research dedicated to time-series forecasting.",
    "JobFinderOS (AI Job Search)": "AI job-search assistant running in Claude Code to score listings, tailor resumes, and prep for interviews.",
    "Block Buzz": "Collaboration platform by Block where humans and AI agents work together in shared channels.",
    "Macro Workspace": "Unified workspace combining email, chat, docs, tasks, and agents backed by shared AI memory.",
    "ha-mcp (Home Assistant MCP)": "MCP server connecting Home Assistant to Claude or ChatGPT for natural-language smart-home control and automation.",
    "AIRI": "Self-hosted open-source AI companion supporting real-time voice chat and playing Minecraft.",
    "WorldMonitor": "Open-source 3D globe dashboard visualizing 65+ live global API feeds (AGPL).",
    "God's Eye View": "Browser-based 3D globe viewer displaying real-time aircraft, ship, satellite, and traffic data.",
    "HyperFrames": "Deterministic code-to-video engine that renders agent-written HTML/CSS/GSAP animations via headless Chrome.",
    "Remotion": "Leading open-source framework for creating and rendering motion graphics and videos programmatically with React.",
    "OpenMontage": "Multi-agent open-source video pipeline that analyzes reference reels, plans scenes, and edits complete videos.",
    "MoneyPrinterTurbo": "Open-source tool that generates full short-form videos (script, voiceover, subtitles, music) from a single topic line.",
    "video-use": "Tool letting coding agents edit videos by reading word-level timestamped transcripts and building cut lists.",
    "claude-video": "Extracts video frames and subtitles so Claude can inspect and analyze video content visually.",
    "OpenCut": "Lightweight open-source video editor running directly in the web browser.",
    "ArtCraft": "Open-source desktop IDE for 2D compositing and 3D pose/camera staging that renders video across 60+ AI models.",
    "Lemo-Opuscar": "Film-style creative direction toolkit designed for Claude Code.",
    "Manim (Community)": "Open-source Python animation engine for math, algorithm, and technical explainers (pairs well with Claude Code).",
    "Opus 5.5 Motion Graphic Collection (claudevideo.org)": "Community index showcasing code-rendered motion graphics and prompts created with Claude Opus 5.5.",
    "awesome-opus5-5-videos": "Curated GitHub collection of notable motion graphic videos and prompts built with Claude Opus 5.5.",
    "Skillry Motion Graphics Reference": "Reference gallery displaying Opus 5.5 code-rendered AI videos alongside their prompts.",
    "Prompt Motion": "Collection of prompt patterns and visual references for code-driven AI motion graphics.",
    "리틱체 (REATIC Font)": "Free commercial Korean display font family (9 styles) built specifically for bold titles and motion-graphic stretch effects.",
    "Voicebox": "Open-source AI voice studio supporting voice cloning and transcription.",
    "VoiceStudio": "Local-first open-source voice generator with built-in audio recording, trimming, and editing.",
    "Chatterbox (Chatterbox-nano)": "Lightweight open-source text-to-speech (TTS) model by Resemble AI that runs smoothly on laptops.",
    "ACE-Step": "Open-source AI music composition model available on GitHub and Hugging Face.",
    "Suno": "Popular AI music generation service producing full songs with vocals from lyrics and style prompts.",
    "Deepgram Nova-3 / ElevenLabs / Cartesia Sonic": "Commercial voice APIs for ultra-fast STT (Deepgram Nova-3), expressive TTS (ElevenLabs v3), and real-time voice (Cartesia Sonic).",
    "ComfyUI": "Leading open-source node-graph GUI and inference engine for building custom image, video, 3D, and audio AI workflows.",
    "Meta Segment Anything (SAM)": "Meta's segmentation model for isolating objects and removing backgrounds from images or video via text or clicks.",
    "HiDream": "Open-source high-quality image generation model designed to run on local GPUs.",
    "Compositor": "Ultra-lightweight (~8-10MB) open-source Photoshop alternative for macOS.",
    "WaterMarks-Remover": "Open-source utility for removing image watermarks and cleaning file metadata.",
    "TRELLIS.2 (Microsoft)": "Microsoft's open-source 3D asset generator supporting image/text-to-3D and localized material or part editing.",
    "Modly": "Open-source tool that generates 3D models from images or prompts using a local GPU.",
    "Rodin Gen-2.5 (Hyper3D)": "Commercial 3D generation platform producing detailed meshes and textures from single images or text.",
    "text-to-cad": "Open-source CAD generator that turns natural-language descriptions into STEP, STL, 3MF, and GLB 3D parts.",
    "Pascal Editor": "Browser-first open-source 3D architectural editor with native MCP and agent-skill support.",
    "Three.js": "Standard JavaScript library for building WebGL and WebGPU 3D scenes in the browser.",
    "Anime.js": "Lightweight MIT-licensed JavaScript library for 2D, SVG, and CSS web animations.",
    "react-force-graph": "React library for interactive 2D, 3D, and VR node-edge graph visualization.",
    "Meta Astryx": "Meta's internal React 19 + StyleX design system featuring a CLI and MCP server so agents query real components without hallucinating.",
    "impeccable": "Design language skill offering polish, bolder, critique, and audit commands to elevate agent-generated UIs.",
    "taste-skill": "Anti-slop frontend design skill instilling clear visual taste and layout discipline into coding agents.",
    "ui-ux-pro-max-skill": "Comprehensive UI/UX design intelligence skill packing 50+ styles, palettes, typography pairings, and framework guidelines.",
    "Nutlope/hallmark": "Design review skill from Together AI that checks fonts, colors, 50 theme candidates, and 8 browser viewports to eliminate AI slop.",
    "jakubkrehel/skills": "14 UI craftsmanship skills by design engineer Jakub Krehel covering spacing, typography, color, accessibility, and copy.",
    "google-labs-code/stitch-skills": "Official Google Labs skills integrating Stitch MCP for cohesive multi-page UI generation.",
    "diagram-design": "Claude Code skill generating 27 types of clean, self-contained HTML architecture and concept diagrams.",
    "kill-ai-slop": "Post-processing design skill focused on stripping generic AI visual clichés from generated interfaces.",
    "im-not-ai / humanizer": "Writing polish skill that removes mechanical AI phrasing and translation-like patterns for natural prose.",
    "pixelfx": "MIT-licensed library rendering 244 procedural pixel-art VFX (fire, explosions, ice, lightning) via code into transparent sprite sheets.",
    "sprite-gen": "Python CLI and agent skill generating cleanly aligned transparent 2D game sprite sheets and looping animation atlases.",
    "PerfectPixel Studio": "Desktop studio app fixing AI sprite artifacts (halo bleed, frame jitter) via chroma-key matting, centroid alignment, and QA loops.",
    "Agent Sprite Forge": "Agent skill turning a single master character image into idle, walk, run, and attack sprite sheets plus map tiles.",
    "Codixel": "Claude Code skill converting reference images into pixel-art characters with background removal, quantization, and code-driven animation.",
    "Pixelbolt": "Deterministic pixel-art renderer (CLI, web studio, and MCP server) turning JSON recipes into sprites, tiles, and fluid VFX.",
    "Sprite Sheet Diffusion": "Local diffusion model generating consistent 2D character animation frames from a reference image and pose sequence.",
    "Game-Dev Agentic Skills": "Structured agent skills and genre blueprints for Godot 4.7+ and Bevy (recommended to install selectively).",
    "Claude Code Game Studios": "Multi-agent studio framework organizing Claude Code into specialized game-dev roles (design, engineering, QA, production).",
    "Kenney Assets": "Standard indie game asset library offering CC0 public-domain 2D sprites, tiles, UI, 3D low-poly models, and audio.",
    "Higgsfield Playable": "Prototyping platform generating playable browser-game code and assets from text prompts or gameplay reference videos.",
    "AnyPS5": "Experimental open-source tool re-linking PS5 executables to run natively on Linux and Windows without an emulator.",
    "Microsoft AI-For-Beginners": "Microsoft's free 24-lesson introductory AI curriculum covering both PyTorch and TensorFlow.",
    "LLM Agent Book (AI-Agent-Book)": "Open-source textbook on AI agent architecture design with 90+ hands-on code examples.",
    "500+ AI/ML/DL Projects with Code": "Open learning repository compiling hundreds of hands-on ML, deep learning, vision, NLP, and agent projects.",
    "awesome-llm-apps": "Practical showcase repository with 100+ clone-and-run AI agent and RAG application examples.",
    "nanochat (Andrej Karpathy)": "Educational open-source project by Andrej Karpathy for training and running a minimal ChatGPT from scratch via a single script.",
    "DeepTutor": "Open-source personal AI tutor that tracks long-term learning history and generates tailored curricula.",
    "OpenMAIC": "Multi-agent AI classroom generating slides, quizzes, simulations, and peer discussions from any topic.",
    "book-to-skill": "Splits technical PDF books into chapter-level agent skills loaded on demand to save tokens (do not redistribute copyrighted books).",
    "academic-research-skills": "End-to-end academic research skill pipeline covering literature review, structuring, drafting, and final checks.",
    "PaperOrchestra": "Multi-agent pipeline coordinating literature review, plotting, outlining, and drafting for academic papers.",
    "Scientific Agent Skills": "160+ scientific research skills covering biology, chemistry, medicine, physics, and data-analysis tool verification.",
    "System Prompts Leaks Archive": "Educational archive of publicly documented system prompt patterns from major AI assistants.",
    "llama.cpp": "Standard C/C++ inference engine for fast, quantized local LLM execution using the GGUF format.",
    "vLLM": "High-throughput production LLM serving engine powered by PagedAttention.",
    "Strata": "Local inference engine optimized for running ultra-large Mixture-of-Experts (MoE) models on consumer hardware.",
    "Colibri": "Local LLM engine that streams active experts from SSD storage to run hundreds-of-billions-parameter models with limited RAM.",
    "AirLLM": "Python library loading one model layer at a time to run large LLMs on low-VRAM GPUs.",
    "FreeToken": "Fast local inference engine keeping hot weights on GPU so 8GB NVIDIA Linux laptops can run large local coding models.",
    "Unsloth": "Open-source fine-tuning library accelerating local LLM training while cutting GPU memory usage.",
    "Open WebUI": "Self-hosted ChatGPT-style web interface for local and API models with real-time voice conversation support.",
    "OmniRoute": "MIT-licensed open-source LLM gateway routing hundreds of models behind a single unified API endpoint.",
    "freellmapi": "Community directory cataloging 34 free-tier LLM providers and 600+ endpoints for personal experimentation.",
    "Cactus Compute (Needle & Mirage)": "Ultra-light edge AI suite featuring a 14MB tool-calling model (Needle) and a 22MB single-pass vision/OCR model (Mirage).",
    "MarkItDown (Microsoft)": "Fast Microsoft utility converting PDF, Word, Excel, and PowerPoint files into clean LLM-friendly Markdown.",
    "Docling (IBM)": "IBM's open-source document parsing library with strong accuracy on complex tables and scanned PDFs.",
    "PaddleOCR (PaddleOCR-VL)": "Open-source multilingual OCR engine excelling at scans, tables, flowcharts, and photographed numbers.",
    "MinerU 2.5": "Open-source PDF and academic paper OCR tool extracting formulas and tables cleanly into Markdown.",
    "NVIDIA OpenShell": "Open-source policy-based sandbox from NVIDIA isolating agent file, process, network, and credential access.",
    "CubeSandbox": "Ultra-lightweight sandbox from Tencent Cloud for safely isolating AI agent code execution.",
    "Flue": "Lightweight open-source sandbox environment for safe automated agent execution.",
    "Omarchy v4.0": "Developer-focused Arch Linux distribution maintained by Basecamp's Omacom foundation.",
    "Hyprland": "Dynamic tiling Wayland compositor for Linux with smooth animations and flexible layouts.",
    "OpenLogi": "Lightweight open-source Rust alternative to Logitech Options+ for mouse and keyboard configuration.",
    "DiscImageStudio": "Open-source C# tool that converts artwork into optical disc data for etching visible images onto CD/DVD/BD-R surfaces.",
    "openai/codex-security": "Official OpenAI AppSec CLI and SDK that builds threat models, verifies vulnerabilities in sandboxes, and proposes patches.",
    "Cloudflare security-audit-skill": "Open-source multi-stage security audit skill from Cloudflare turning coding agents into consistent security reviewers.",
    "NVIDIA SkillSpector": "Security scanner from NVIDIA that inspects third-party agent skills for hidden malware and prompt injection.",
    "Claude-BugHunter": "Bug bounty and penetration-testing workflow skills (use strictly on owned or written-authorized targets).",
    "Craft Anything": "Rust-based MCP and CLI engine performing clean-room (Study→Build→Check) software analysis and reconstruction (respect copyright/ToS).",
    "REA (Reverse Engineer Anything)": "Local-first MCP tool and skill for analyzing binaries, apps, and websites (verify legal and license scope).",
    "reverse-skill": "Single-router skill collection unifying 20+ reverse-engineering and pentesting workflows for IDA and Ghidra.",
    "Ghidra": "Open-source software reverse-engineering framework developed by the NSA.",
    "Sherlock": "Open-source OSINT tool that checks username availability across 400+ websites.",
    "Holehe": "OSINT security-check CLI verifying which online services an email address is registered on.",
    "authentik": "Self-hosted open-source identity provider supporting SSO, OAuth2, SAML, and LDAP.",
    "Heretic": "Research tool for adjusting refusal behavior and tone in open-weight models without retraining (use responsibly).",
}


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    data["meta"]["subtitle_en"] = "Curated Directory of AI Agent Open Source, Skills, MCP Servers, Apps & Tools"

    for i, tr in enumerate(data["trends"]):
        tr["title_en"], tr["summary_en"] = TRENDS_EN[i]

    for cat in data["categories"]:
        cat["summary_en"] = CAT_SUMMARY_EN[cat["id"]]

    missing = []
    for t in data["tools"]:
        if t["name"] in NAME_EN:
            t["name_en"] = NAME_EN[t["name"]]
        if t["subcategory"] not in SUBCAT_EN:
            raise ValueError(f"Missing subcategory_en: {t['subcategory']}")
        t["subcategory_en"] = SUBCAT_EN[t["subcategory"]]
        if t.get("description_en"):
            continue  # inline description_en in data/tools.json wins over the table above
        if t["name"] in DESC_EN:
            t["description_en"] = DESC_EN[t["name"]]
        else:
            missing.append(t["name"])

    if missing:
        raise ValueError(f"Missing English descriptions for {len(missing)} tools: {missing}")

    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated data/tools.json with English translations for all {len(data['tools'])} tools.")


if __name__ == "__main__":
    main()
