🌐 **English** | [한국어 (Korean)](05-opus-5-5-prompting-12-commandments.ko.md)

# 5. Anthropic Opus 5.5 Prompting: 12 Official Commandments

> Practical guide to Anthropic's **12 Commandments for Opus 5.5 prompting**, structured for immediate adoption in Claude Code (`CLAUDE.md` / `AGENTS.md`) and long-running agentic sessions.

[🏠 Back to Home](../README.md) · [📖 All Guides](README.md) · [🌐 Web Guide Reader](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

---

## 1. Effort Levels & Configuration (Commandments 1–5)

| # | Commandment | Practical Takeaway |
|---:|---|---|
| **1** | **Start with `medium` effort level** | Use `medium` as your default baseline instead of jumping straight to `high`/`max` for the best balance of speed, cost, and quality. |
| **2** | **Let Opus test effort levels for you** | Instead of guessing, ask Opus to benchmark and recommend the right effort level for a given task complexity. |
| **3** | **Use `AGENTS.md` in Claude Code** | Claude Code supports the cross-tool `AGENTS.md` convention alongside `CLAUDE.md`, simplifying multi-agent repository setup. |
| **4** | **Switch effort mid-conversation (cache preserved)** | Changing `/effort` mid-session preserves your prompt cache—run exploration at `low`/`medium` and bump to `high` only for tricky architecture or debugging steps. |
| **5** | **Usage reset credits accumulate (Opus 5.5)** | Unused quota reset credits can accumulate (check your Opus 5.5 expiration window). |

---

## 2. Long Sessions, Checklists & Time Budgets (Commandments 6–10)

| # | Commandment | Practical Takeaway |
|---:|---|---|
| **6** | **Reasoning extraction is blocked (anti-distillation)** | Do not prompt for raw chain-of-thought extraction; ask for structured decisions, concise rationale, and verifiable outputs instead. |
| **7** | **Prevent sluggish follow-ups in long conversations** | In long threads, Opus may re-examine earlier turns even for quick questions. Add an instruction to **assume prior responses are complete unless told otherwise**. |
| **8** | **Prevent mid-task stalls with self-managed checklists** | On very long tasks, instruct Opus to create a checklist upfront and check off completed items as it goes so execution doesn't stall partway. |
| **9** | **Give Opus a time budget** | Opus 5.5 can pace itself to fit a stated time limit—explicitly specify time budgets when you want bounded execution. |
| **10** | **State when time matters to finish faster** | Explicitly noting in your prompt that time is important reduces unnecessary detours and shortens completion time. |

---

## 3. UI Design & Visual Tooling (Commandments 11–12)

| # | Commandment | Practical Takeaway |
|---:|---|---|
| **11** | **Provide a design system to escape generic template UIs** | Supplying concrete design tokens and rules (e.g., `DESIGN.md`, Astryx, impeccable) lifts output far above generic AI-generated templates. |
| **12** | **Pair chart/screenshot tasks with PIL/OpenCV Zoom & Crop tools** | Opus excels at reading charts and screenshots; giving it local zoom/crop tools (PIL/OpenCV) lets it inspect fine details while consuming far fewer tokens. |

---

## 4. Drop-In `CLAUDE.md` / `AGENTS.md` Snippet

Add these rules to your project's `CLAUDE.md` or `AGENTS.md`, or ask Claude to apply them at the start of a session:

```markdown
## Opus 5.5 Working Guidelines
- Start with `medium` effort; adjust mid-session when complexity changes (prompt cache is preserved).
- Assume prior completed turns are done unless I explicitly ask to revisit them—keep short follow-up answers concise.
- For long multi-step tasks, write a numbered checklist first and check off each item as you complete it until all items are done.
- Respect any stated time budget or urgency constraints by prioritizing high-impact steps first.
- For UI work, follow the repository's design system (`DESIGN.md` or component tokens) rather than generic defaults.
- When inspecting dense charts or screenshots, use local PIL/OpenCV zoom & crop scripts to inspect details with fewer tokens.
```

---

👈 Previous: [4. Claude Projects (Beta), Desktop Tips, 7 New Features & API Credits](04-projects-desktop-and-workspace-features.md) · 📖 [Back to All Guides](README.md)
