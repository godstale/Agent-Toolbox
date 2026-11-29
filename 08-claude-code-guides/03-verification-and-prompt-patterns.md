🌐 **English** | [한국어 (Korean)](03-verification-and-prompt-patterns.ko.md)

# 3. Verification Pipeline, Code Mode, Model Selection & Expert Prompt Patterns

> Consolidated practical engineering guides published over the past two weeks (mid-to-late Nov 2026): **how the Claude Code team verifies AI-written code**, **experimental Code Mode**, **Anthropic's 4-model selection playbook**, and **expert prompting/critic patterns from 50 Fable 5.2 projects**.

[🏠 Back to Home](../README.md) · [📖 All Guides](README.md) · [🌐 Web Guide Reader](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

---

## 1. Claude Code Team's Verification Pipeline (Post #1181)

When AI writes ~90% of code, manual line-by-line review becomes the bottleneck. The Claude Code team shifts developers from reading every line to designing **verifiable completion criteria and execution evidence**.

### 1) Repository-Specific `verify` Skill (`.claude/skills/verify`)
Codify real execution checks before relying solely on unit tests:
- **Web apps:** Browser automation clicking real buttons and verifying DOM/visual state
- **Mobile apps:** Simulator + MCP verification
- **Backend services:** Boot local server and send real requests/assertions

### 2) 3 High-ROI Test Types for AI Agents

| Test Type | Mechanism | Why It Works Against AI Bugs |
|---|---|---|
| **End-to-End (E2E)** | Exercises the full user flow from start to finish | #1 recommendation if picking one; fails if the integrated user journey breaks |
| **Property-Based** | Defines invariants and generates thousands of random inputs | AI does not hand-craft the inputs, exposing unexpected edge cases |
| **Differential** | Feeds identical inputs to old vs. new implementations | Catches subtle behavioral regressions during migrations and major refactors |

> **Flaky tests:** Leaving flaky tests in place trains agents to blindly retry until green. Quarantine or remove unfixable flaky tests with an explicit written record.

### 3) 3-Round Rule, Commit Gates & Anti-Reward-Hacking
- **3-Round Rule:** Escalate to a human after 3 consecutive failed verification attempts to avoid burning tokens in loops.
- **Commit Gates:** Roll out progressively (`Off` → `Observe` → `Enforce`, with an escape hatch after 2 blocks per session). Built via Git or Claude Code hooks.
- **Base-Branch `REVIEW.md`:** Have AI reviewers read `REVIEW.md` from the **base branch** rather than the modified branch so the agent cannot alter its own grading rubric.

---

## 2. Experimental Code Mode (v2.1.323+, Post #1171)

Code Mode lets Claude batch multiple `Bash`, `Read`, `Edit`, and MCP tool calls inside a **JavaScript execution block**, running independent commands in parallel and returning only filtered results to save context and latency.

```bash
claude --version && claude update
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```

- **Global opt-in:** Add `"CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "1"` under `env` in `~/.claude/settings.json` (ignored in project-level settings for security).
- **Inspect generated JS:** Press `Ctrl + O` in the transcript to expand the `Code` row.
- **Limitations:** Interactive terminal CLI only (not supported in VS Code extension, Desktop app, cloud sessions, `-p` mode, Bedrock/Vertex/Foundry, or ZDR/HIPAA orgs).

---

## 3. Claude 4-Model Selection Playbook (Post #1171)

Anthropic's Nov 9, 2026 playbook recommends **starting with `Opus 5.5 + effort medium`** for most tasks.

| Model | Profile | Best Fit |
|---|---|---|
| **Haiku 5.5** | Fastest, lowest cost | Bulk classification, extraction, routing, lightweight subagent exploration |
| **Sonnet 5.5** | Speed/intelligence balance | Routine coding, general knowledge work, standard multi-step flows |
| **Opus 5.5** | **Recommended default** | Complex agentic coding, architecture analysis, long stable sessions |
| **Fable 5.2** | Top-tier long-horizon reasoning | Hardest problems Opus misses, marathon loops, manager/reviewer roles |

### 4 Cost & Quality Principles
1. **Tune `effort` before upgrading tiers** (each model tier roughly doubles token price).
2. **Token rate ≠ cost per task:** Cheap models that fail and retry often cost more overall.
3. **Escalate only failures** in batch workloads.
4. **Protect prompt cache:** Avoid switching models mid-session; instead, pin subagents to Haiku/Sonnet for isolated subtasks.

---

## 4. Expert Prompt Patterns (50 Fable 5.2 Projects, Post #1179)

1. **Lock design specs upfront:** Provide reference images, physical dimensions, shared layout files, and numbered priorities (`1. quality, 2. 60fps, 3. <100KB`).
2. **Delegate specialist media:** Pair coding models with dedicated image, 3D (Tripo), video (Seedance), or audio (Suno) tools.
3. **Independent visual critic loop + stop condition:** Have a separate subagent inspect screenshots without seeing source code, and define an explicit stop condition (e.g., *"until only minor issues remain"*).
4. **Watch out for self-grading bias:** Models routinely rate their own outputs 9/10 regardless of flaws—always pair with external checks or quantitative metrics.

---

## References

- Companion Post (KR): [Claude Code Team Verification Pipeline (#1181)](https://godstale.mycafe24.com/?p=1181)
- Companion Post (KR): [Code Mode, Lydia Hallie & 4-Model Playbook (#1171)](https://godstale.mycafe24.com/?p=1171)
- Companion Post (KR): [Expert Prompt Patterns from 50 Fable 5.2 Works (#1179)](https://godstale.mycafe24.com/?p=1179)
- Anthropic Dev Blog: [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- Anthropic Dev Blog: [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/)

---

👈 Previous: [2. Modern Claude Code Setup & Security](02-permissions-security-and-setup.md) · 👉 Next: [4. Claude Projects (Beta), Desktop Tips & New Features](04-projects-desktop-and-workspace-features.md)
