🌐 **English** | [한국어 (Korean)](01-official-best-practices-2026-11.ko.md)

# 1. Updated Claude Code Best Practices (Nov 2026 Official Docs)

> Based on Anthropic's **Claude Code Best Practices** documentation update (Nov 25, 2026), this guide summarizes **3 legacy habits to drop**, **2 essential habits to keep**, and **3 emergency recovery controls** when Claude goes off track.

[🏠 Back to Home](../README.md) · [📖 All Guides](README.md) · [🌐 Web Guide Reader](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

---

## Quick Comparison

| Area | Legacy Habit (Older Models) | Recommended Practice (Nov 2026 Official Docs) |
|---|---|---|
| **Emphasis wording** | Heavy `IMPORTANT`, `NEVER`, `YOU MUST`, exclamation marks | Plain, calm, specific statements |
| **Thinking depth** | Typing `"think hard"`, `"ultrathink"`, `"don't stop"` | Control reasoning budget via `/effort` (`low` to `max`) |
| **`CLAUDE.md` size** | Long repo tours, tech stacks, and accumulated rules | Keep lean with only non-obvious constraints; run `/doctor prompt-audit` |
| **Prompting style** | Vague one-line request followed by repeated corrections | Provide concrete files/symptoms/targets; ask Claude to interview you when unclear |
| **Completion checks** | Trusting `"Done!"` and manually inspecting everything | Supply self-verification commands/checks and require execution evidence |
| **Recovery** | Arguing in a polluted thread for turns | Immediately use `Esc`, `Esc`×2 (`/rewind`), or `/clear` |

---

## 3 Old Habits to Drop

### 1. Stop Shouting Emphasis (`IMPORTANT`, `NEVER`, `YOU MUST`)

Older models often needed emphatic formatting to follow strict constraints. Modern models (Opus 5.5, Sonnet 5.5, Fable 5.2) follow instructions much more literally, so aggressive wording can cause over-application or rigid behavior.

- Write instructions in plain, direct language.
- If a rule must never be broken, move it out of prose into **`permissions.deny`** or **Hooks**.

### 2. Replace Thinking Phrases with `/effort` Levels

Instead of prompt phrases like `"think hard"` or `"ultrathink"`, configure the reasoning budget directly with `/effort`:

1. `low`: Fast, inexpensive execution for simple edits and lookups.
2. `medium`: Default balanced starting point for most daily coding tasks.
3. `high`: Complex refactoring, multi-file debugging, and edge-case analysis.
4. `xhigh`: High-complexity architecture design and difficult root-cause tracing.
5. `max`: Maximum reasoning budget for the hardest problems (model support varies).

### 3. Keep `CLAUDE.md` Short and Audited

Modern models read your repository directly to infer folder structure and tech stack. Bloated or conflicting `CLAUDE.md` files dilute attention and degrade accuracy.

- Keep only repository-specific commands (build/test/lint) and hidden constraints not discoverable from code.
- Run **`/doctor prompt-audit`** to detect stale facts, contradictory rules, and legacy emphasis patterns with a suggested diff.

---

## 2 Essential Habits to Adopt

### 4. Be Specific — and Ask Claude to Interview You When Unclear

- Include target files, reproduction steps, observed errors, and expected behavior.
- When requirements are ambiguous, ask Claude to **interview you first** before writing code so design trade-offs are resolved upfront.

### 5. Give Self-Verification Methods and Require Evidence

An agent saying `"Fixed"` is a claim, not proof.

- Provide runnable verification commands (tests, type checks, linters) or visual inspection steps.
- Require actual command output or verification evidence before accepting completion.

---

## 3 Emergency Buttons When Claude Gets Stuck

| Control | How to Trigger | When to Use |
|---|---|---|
| **1. Interrupt** | `Esc` (once) | Stop an active turn immediately when Claude heads in the wrong direction. |
| **2. Rewind (Checkpointing)** | `Esc` twice (empty input) or `/rewind` | Restore code + conversation, code only, or conversation only to a prior checkpoint. **Note:** Checkpointing tracks Claude's file edit tools (`Edit`/`Write`) and does not track arbitrary `Bash` file mutations or external edits—always pair with **Git commits**. |
| **3. Reset Context** | `/clear` | Clear noisy history between unrelated tasks or after a tangled debugging session. |

---

## References

- AI 비밀무기 (YouTube, KR): [클로드코드 사용법이 완전히 바뀌었습니다 (Nov 25 Official Docs)](https://www.youtube.com/watch?v=GWydKZ8udfo)
- Anthropic Docs: [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices)
- Anthropic Docs: [Model Configuration & Effort Levels](https://code.claude.com/docs/en/model-config)
- Anthropic Docs: [Checkpointing](https://code.claude.com/docs/en/checkpointing)

---

👉 Next Guide: [2. Modern Claude Code Setup: Auto Mode, Deny Lists, Sandbox, Hooks & Security](02-permissions-security-and-setup.md)
