🌐 **English** | [한국어 (Korean)](README.ko.md)

# 📖 Claude Code Usage Guides & Changelog Handbook

> Practical usage guides and workflow updates for Claude Code based on Anthropic's latest official documentation (Nov–Dec 2026), Opus 5.5 prompting guidelines, team talks, and recent feature releases.

[🏠 Back to Home](../README.md) · [🌐 Interactive Web Guide Page](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en) · [🧰 Tool Search](https://godstale.github.io/Agent-Toolbox/?lang=en)

**5 guides** · Last updated: `2026-12-06`

## Guide Index

| # | Guide | Focus | Read |
|---:|---|---|---|
| 1 | **Updated Claude Code Best Practices (Nov 2026 Official Docs)** | `Best Practices` | [Open Guide](01-official-best-practices-2026-11.md) |
| 2 | **Modern Claude Code Setup: Auto Mode, Deny Lists, Sandbox, Hooks & Security** | `Setup & Security` | [Open Guide](02-permissions-security-and-setup.md) |
| 3 | **Verification Pipeline, Code Mode, Model Selection & Expert Prompt Patterns** | `Verification & Prompts` | [Open Guide](03-verification-and-prompt-patterns.md) |
| 4 | **Claude Projects (Beta), Desktop Tips, 7 New Features & API Credits** | `New Features` | [Open Guide](04-projects-desktop-and-workspace-features.md) |
| 5 | **Anthropic Opus 5.5 Prompting: 12 Official Commandments** | `Opus 5.5 Prompting` | [Open Guide](05-opus-5-5-prompting-12-commandments.md) |

## 1. Updated Claude Code Best Practices (Nov 2026 Official Docs)

Based on Anthropic's Nov 25, 2026 Best Practices update: 3 old habits to drop (emphasis shouting, legacy thinking phrases, bloated CLAUDE.md), 2 essential habits (specific specs/interviewing, self-verification evidence), and 3 emergency recovery buttons (Esc, /rewind, /clear).

- Drop habit #1: Remove shouting emphasis (IMPORTANT, NEVER, YOU MUST) that causes modern models to over-apply rules
- Drop habit #2: Replace legacy thinking phrases ('think hard', 'ultrathink') with /effort 5 levels (low, medium, high, xhigh, max)
- Drop habit #3: Keep CLAUDE.md lean—only include project-specific constraints not obvious from the codebase, and run /doctor prompt-audit
- Keep habit #1: Give specific files, symptoms, and target outcomes; ask Claude to interview you when requirements are unclear
- Keep habit #2: Provide verification methods (tests, screenshots) and require execution evidence rather than verbal claims
- 3 emergency buttons: Esc (interrupt), Esc×2 or /rewind (checkpoint restore; excludes raw Bash edits), /clear (reset context)

👉 [Read full guide →](01-official-best-practices-2026-11.md)

**Sources:** [YouTube: AI 비밀무기 (Nov 25 Official Docs Guide, KR)](https://www.youtube.com/watch?v=GWydKZ8udfo) · [Anthropic Docs: Claude Code Best Practices](https://code.claude.com/docs/ko/best-practices) · [Anthropic Docs: Model Config (5 Effort Levels)](https://code.claude.com/docs/ko/model-config) · [Anthropic Docs: Checkpointing & Rewind](https://code.claude.com/docs/ko/checkpointing)

## 2. Modern Claude Code Setup: Auto Mode, Deny Lists, Sandbox, Hooks & Security

Official setup principles from Anthropic's Claude Code team (Lydia Hallie): Auto Mode as default (14% human vs 89% classifier), permissions.deny hard blocks, /sandbox OS isolation, exit 2 verification hooks, and defending against .claude/settings.json supply-chain poisoning.

- Auto Mode as default: Solves approval fatigue (14% human vs 89% classifier catch rate); define trusted scope via autoMode.environment
- Deny list (permissions.deny): Hard-blocks irreversible actions (.env reads, rm -rf, force push) before the classifier even runs
- 3 questions to choose deny rules: (1) Is it reversible? (2) Does it affect external systems? (3) Could it leak secrets?
- Layered isolation: Complement deny lists with OS-level /sandbox and isolated cloud sessions against third-party script leaks
- Enforce via harness, not prose: Move ignored CLAUDE.md rules into deny lists and TaskCompleted/Stop hooks returning exit 2 on failure
- Supply-chain hygiene: Always inspect .claude/settings.json hooks before trusting cloned third-party repositories

👉 [Read full guide →](02-permissions-security-and-setup.md)

**Sources:** [YouTube: 마일드코드 (Claude Code Team Standard Setup, KR)](https://www.youtube.com/watch?v=Swgj9hHdW9U) · [Lydia Hallie Talk: Rethinking Claude Code Best Practices](https://www.youtube.com/watch?v=vlfCjWuv4es) · [Companion Post (KR): 7 Claude Code Shifts (#1168)](https://godstale.mycafe24.com/?p=1168) · [Companion Post (KR): .claude/settings.json Poisoning Alert (#1184)](https://godstale.mycafe24.com/?p=1184)

## 3. Verification Pipeline, Code Mode, Model Selection & Expert Prompt Patterns

Consolidated engineering workflows from the last 2 weeks: Claude Code team's verify skill, 3 high-ROI test types & commit gates, experimental Code Mode, Anthropic's 4-model selection playbook, and expert prompt/critic-loop patterns from 50 Fable 5.2 projects.

- verify skill (.claude/skills/verify): Codify real app execution checks (browser, simulator, local server) per repository
- 3 high-ROI test types: E2E, Property-Based, and Differential tests + 3-Round failure rule before escalating to humans
- Prevent reward hacking: Have AI reviewers read REVIEW.md from the base branch rather than the modified branch
- Code Mode (v2.1.323+): Enable CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 to batch/filter tool calls in JS (inspect via Ctrl+O)
- 4-model playbook: Start with Opus 5.5 + medium effort; tune effort before upgrading tiers and pin subagents to Haiku/Sonnet to protect prompt cache
- Expert prompt patterns: Upfront layout specs, delegating media to specialist tools, and independent visual critic loops with explicit stop conditions

👉 [Read full guide →](03-verification-and-prompt-patterns.md)

**Sources:** [Companion Post (KR): Claude Code Team Verification Pipeline (#1181)](https://godstale.mycafe24.com/?p=1181) · [Companion Post (KR): Code Mode & 4-Model Playbook (#1171)](https://godstale.mycafe24.com/?p=1171) · [Companion Post (KR): Expert Prompt Patterns from 50 Works (#1179)](https://godstale.mycafe24.com/?p=1179) · [Anthropic Dev Blog: How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)

## 4. Claude Projects (Beta), Desktop Tips, 7 New Features & API Credits

Guide to coordinator-driven Claude Projects (Beta), Desktop app productivity tips (/btw, panes, visual annotations), Anthropic's 7 new workspace features (Meetings, Whiteboards, Sheets, Data, Interactive Connectors, Themes, Advisor), and claiming Max/Ultra monthly API credits.

- Claude Projects (Beta): Coordinator delegates tasks to independent cloud threads that keep running even when your laptop is closed
- Where to put rules: Repo-specific rules in CLAUDE.md, cross-repo rules in Project Instructions, decisions in Project Memory (local hooks/settings do not sync to cloud)
- Desktop app tips: Cmd+/ shortcuts, split panes & always-on-top pinning, built-in browser UI annotations, /btw side chat, inline paragraph replies, scheduled tasks
- 4 collaboration tools: Claude Meetings (live call participation), Whiteboards, Sheets, and Claude Data (GA with Certified queries)
- 3 extensions & optimizations: Interactive Connectors (MCP Apps UI), Claude Themes ($.theme.set Mods API), and Advisor (/advisor Sonnet execution + Opus advice)
- Max ($100) / Ultra ($200) monthly API credits: Must manually link your Console org in Settings > Billing (expires monthly, no rollover)

👉 [Read full guide →](04-projects-desktop-and-workspace-features.md)

**Sources:** [Companion Post (KR): Claude Projects (Beta) & Desktop Tips (#1175)](https://godstale.mycafe24.com/?p=1175) · [Companion Post (KR): 7 New Anthropic Claude Features (#1177)](https://godstale.mycafe24.com/?p=1177) · [Companion Post (KR): Top 10 Claude Updates & API Credits (#1178)](https://godstale.mycafe24.com/?p=1178)

## 5. Anthropic Opus 5.5 Prompting: 12 Official Commandments

Summary of Anthropic's 12 Commandments for Opus 5.5 prompting: starting at medium effort with cache-preserving mid-session switching, AGENTS.md support, preventing sluggish long-thread follow-ups, self-managed checklists, time budgets, design systems, and PIL/OpenCV zoom/crop tooling.

- Effort management: Start with medium, switch mid-conversation with prompt cache preserved, and let Opus test optimal effort levels
- AGENTS.md & anti-distillation: Claude Code supports AGENTS.md; raw reasoning extraction is blocked to prevent distillation
- Long-session stability: Instruct Opus to treat prior answers as completed unless asked, and use self-managed checklists to prevent mid-task stalls
- Time budgets & pacing: Specify a time budget for adaptive pacing, or state that time is important to shorten completion time
- UI & visual efficiency: Supply a design system to avoid generic templates, and pair charts/screenshots with PIL/OpenCV zoom/crop tools to save tokens

👉 [Read full guide →](05-opus-5-5-prompting-12-commandments.md)

---

### Browse Tool Categories

[💻 Coding & Dev Workflows](../01-coding-and-dev/README.md) · [⚡ Productivity, Collaboration & Business](../02-productivity-and-business/README.md) · [🎨 Media, Design & Creative](../03-media-and-creative/README.md) · [🎮 Game Dev & Assets](../04-game-dev/README.md) · [📚 Education, Learning & Research](../05-education-and-research/README.md) · [🖥️ Local AI, Serving & Infrastructure](../06-local-ai-and-infra/README.md) · [🛡️ Security, Reverse Engineering & OSINT](../07-security-and-osint/README.md)
