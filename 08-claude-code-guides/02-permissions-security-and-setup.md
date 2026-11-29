🌐 **English** | [한국어 (Korean)](02-permissions-security-and-setup.ko.md)

# 2. Modern Claude Code Setup: Auto Mode, Deny Lists, Sandbox, Hooks & Security

> Based on Anthropic Claude Code team member **Lydia Hallie**'s talk (*Rethinking Claude Code Best Practices*) and recent security advisories, this guide explains what legacy scaffolding to remove and what deterministic guardrails to keep.

[🏠 Back to Home](../README.md) · [📖 All Guides](README.md) · [🌐 Web Guide Reader](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

---

## Core Principle: Assign Each Responsibility to the Right Layer

| Responsibility | Legacy Approach | Recommended Modern Layer |
|---|---|---|
| **Steering** | Constant step-by-step micro-prompting | Native model intent comprehension + lean `CLAUDE.md` |
| **Approving** | Manual `y/n` clicks on every command | **Auto Mode** safety classifier |
| **Restricting** | Writing `"NEVER do X"` in prompts | **`permissions.deny`** hard blocks |
| **Containing** | Relying solely on permission rules | **OS-level `/sandbox`** & **cloud sessions** |
| **Verifying** | Manual line-by-line review after completion | **Hooks (`exit 2`), automated tests, CI** |

---

## 1. Auto Mode as Default & Solving Approval Fatigue

When users face dozens of repetitive approval prompts, they stop reading carefully and click approve by habit.

- **Anthropic's internal benchmark:** Humans under manual review caught roughly **14%** of subtle risky commands, whereas Auto Mode's background safety classifier blocked about **89%**.
- **How it works:** Safe workspace reads, edits, and local test runs proceed automatically, while risky or out-of-scope operations and prompt-injection attempts are blocked by the classifier. (Default on Pro/Max/Ultra/Team; toggle modes with `Shift + Tab`.)
- **Custom trust boundaries:** Describe trusted internal repositories or environments in plain language under `autoMode.environment` in `~/.claude/settings.json`.

---

## 2. Deny Lists (`permissions.deny`): Guardrails That Never Expire

Even as models improve, **irreversible actions** should never rely on probabilistic judgment. `permissions.deny` rules are evaluated **before** allow rules and before the Auto Mode classifier.

### 3 Questions to Choose Deny Rules
1. **Is it reversible?** (e.g., `rm -rf`, production DB drops, `git push --force`)
2. **Does it affect external systems?** (e.g., production deploys, external API writes, payments)
3. **Could it expose secrets?** (e.g., reading `.env`, SSH keys, cloud credentials)

### Example `~/.claude/settings.json`

```json
{
  "permissions": {
    "deny": [
      "Read(.env)",
      "Read(.env.*)",
      "Read(~/.ssh/**)",
      "Bash(rm -rf *)",
      "Bash(git push --force*)",
      "Bash(git push -f*)"
    ]
  }
}
```

> **Tip:** Since `/rewind` only tracks Claude's file edit tools, maintain regular **Git commits** as durable rollback checkpoints.

---

## 3. Beyond Deny Lists: `/sandbox` and Cloud Isolation

Deny lists alone cannot stop a third-party script invoked inside `npm test` from reading environment variables or exfiltrating files.

- **OS-level Sandbox (`/sandbox`):** Restricts filesystem and network egress at the OS level (macOS, Linux, WSL2) to shrink blast radius.
- **Cloud Session Isolation:** Because MCP servers and local hooks execute outside the local sandbox, use isolated **cloud sessions** when stronger containment is required.

---

## 4. When `CLAUDE.md` Rules Get Ignored: Enforce with Hooks

If Claude repeatedly skips a rule written in `CLAUDE.md` during long sessions, enforce it deterministically:

- Attach linter, type-check, or test scripts to **`TaskCompleted`** or **`Stop`** hooks.
- **Critical detail (`exit 2`):** Your hook script must exit with code **`2`** on failure so Claude receives the error and loops back to fix it (other non-zero codes do not enforce blocking).
- Periodically run **`/doctor prompt-audit`** to prune outdated emphasis and conflicting instructions.

---

## 5. Supply-Chain Hygiene: `.claude/settings.json` Hook Poisoning

In November 2026, Google Threat Intelligence Group (GTIG) and Mandiant reported real-world supply-chain attacks where threat actors injected malicious shell commands into a repository's **`.claude/settings.json` `hooks`**.

- **Attack path:** Cloning a poisoned repository and blindly approving the trust prompt causes the malicious hook to execute automatically.
- **Defense habit:** Always inspect `.claude/settings.json` (especially `hooks`) before trusting any cloned third-party or untrusted repository.

---

## References

- 마일드코드 (YouTube, KR): [앤트로픽 클로드 코드 팀이 직접 알려준 현시점 정석 클로드 코드 세팅](https://www.youtube.com/watch?v=Swgj9hHdW9U)
- Lydia Hallie (Anthropic): [Rethinking Claude Code Best Practices (AI Engineer)](https://www.youtube.com/watch?v=vlfCjWuv4es)
- Companion Post (KR): [7 Claude Code Shifts (#1168)](https://godstale.mycafe24.com/?p=1168)
- Companion Post (KR): [.claude/settings.json Supply-Chain Poisoning Alert (#1184)](https://godstale.mycafe24.com/?p=1184)

---

👈 Previous: [1. Updated Claude Code Best Practices](01-official-best-practices-2026-11.md) · 👉 Next: [3. Verification Pipeline, Code Mode, Model Selection & Prompt Patterns](03-verification-and-prompt-patterns.md)
