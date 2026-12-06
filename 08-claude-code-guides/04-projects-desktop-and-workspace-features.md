🌐 **English** | [한국어 (Korean)](04-projects-desktop-and-workspace-features.ko.md)

# 4. Claude Projects (Beta), Desktop Tips, 7 New Features & API Credits

> Moving beyond a single terminal window: **coordinator-driven Claude Projects (Beta)**, **Claude Desktop productivity tips**, **7 new Anthropic workspace & agent features (Nov 2026)**, and **how to claim Max/Ultra monthly API credits**.

[🏠 Back to Home](../README.md) · [📖 All Guides](README.md) · [🌐 Web Guide Reader](https://godstale.github.io/Agent-Toolbox/guides.html?lang=en)

---

## 1. Claude Projects (Beta): Coordinator + Parallel Cloud Threads (Post #1175)

Inside the Claude Code tab, **Projects (Beta)** acts as a persistent workspace where a **Coordinator** splits incoming goals and delegates them to independent **cloud sandbox threads** that keep running even when your laptop is closed.

| Aspect | Subagent | Local Session | Claude Projects (Beta) |
|---|---|---|---|
| **Execution** | Inside parent session | Local machine | Independent sessions (cloud by default; optional `Work locally`) |
| **Lifetime** | Ends with parent | Until closed | Persists across the project |
| **Orchestration** | Parent session | Manual | Coordinator (Claude) |
| **Shared Context** | Passed per prompt | Re-typed manually | Auto-loads Project Instructions (up to 16k chars) & Project Memory |
| **Laptop Closed** | Stops | Stops | **Cloud threads continue running** |

### Where to Place Rules
- **`CLAUDE.md` (inside repo):** Repo-specific build/test commands and code conventions. Cloud threads read root `CLAUDE.md`, `.claude/CLAUDE.md`, and `.claude/rules/`—local `~/.claude/CLAUDE.md`, `.mcp.json`, and local hooks do not sync to cloud.
- **Project Instructions (Memory tab):** Cross-repo workflows, PR rules (e.g., open draft PRs, ask before merging), approval boundaries.
- **Project Memory (Memory tab):** Decisions automatically recorded by Claude (explicitly say *"remember this"* for key architectural choices).

### Quota & Cache Tips
- New projects default to **Opus + high effort**; lower them in `Project settings > General` initially and instruct the coordinator to propose threads before launching.
- Start a **fresh thread** for new tasks rather than reviving idle threads past the 1-hour prompt cache TTL.

---

## 2. Claude Desktop App Productivity Tips (Standard Sessions, Post #1175)

| Goal | Action / Shortcut |
|---|---|
| **Discover shortcuts** | Press `Cmd + /` to view all shortcuts |
| **Organize sessions** | `Cmd + N` for new sessions; group via sidebar **Sections** |
| **Split & pin panes** | Split panes, pop out & **Pin always on top**, `Cmd`-drag to swap panes |
| **Visual feedback** | Draw directly on screenshots or click UI elements in the **built-in browser** to annotate |
| **Side chat (`/btw`)** | Fork a side question without derailing the main thread (`SendMessage` bridges back) |
| **Inline paragraph replies** | Queue replies on specific paragraphs and send together |
| **Scheduled tasks & archive** | Schedule one-off future runs and archive finished sessions |

---

## 3. 7 New Anthropic Claude Features (Nov 2026, Post #1177)

| Feature | Status | Availability | Key Capability |
|---|---|---|---|
| **1. Claude Meetings** | Beta | Team & Enterprise (Google Meet first) | Joins live calls, drafts docs/boards in real time, builds post-meeting hub |
| **2. Claude Whiteboards** | Beta | All paid plans | Shared visual canvas, sticky-note clustering, region-scoped Q&A |
| **3. Claude Sheets** | Beta | All paid plans | Live multi-tab spreadsheets with formulas, dropdowns & cell-change tracking |
| **4. Claude Data** | **GA** | All paid plans (formerly Dashboards) | Snowflake/BigQuery/Salesforce integration, Certified query badges, Data Stories |
| **5. Interactive Connectors** | Rolling out | MCP Apps partners (Notion, Box, Adobe, etc.) | Embeds live partner app UIs beside chat for approval-gated co-editing |
| **6. Claude Themes** | Public (v2.1.324+) | Claude Code Desktop | Mods-based `$.theme.set` API for palettes & animated backgrounds (`theme-examples`) |
| **7. Claude Advisor** | Beta | Messages API & Claude Code (`/advisor`) | Fast execution via Sonnet/Haiku + on-demand Opus advice at complex decision points |

---

## 4. Plan Renaming & Claiming Max/Ultra Monthly API Credits (Post #1178)

Max 20x was renamed to **Ultra**. **Max ($100/mo)** and **Ultra ($200/mo)** plans now include **$100 and $200 in monthly Claude Platform API credits**, respectively.

- **Manual opt-in required:** Go to `claude.ai` → `Settings > Billing` and click **`Link organization`** to connect your Claude Console organization.
- **Scope & expiration:** Valid for Claude Platform API calls; **expires at the end of each billing cycle (no rollover)** and cannot expand interactive Claude Code web/CLI chat limits.
- **Ultra 5-hour cap lifted:** Verified Ultra accounts have the short-term 5-hour cap removed (weekly cap still applies).

---

## References

- Companion Post (KR): [Claude Projects (Beta), Desktop Tips & Orca Chat UI (#1175)](https://godstale.mycafe24.com/?p=1175)
- Companion Post (KR): [7 New Anthropic Claude Features (#1177)](https://godstale.mycafe24.com/?p=1177)
- Companion Post (KR): [Top 10 Claude Updates & Monthly API Credits (#1178)](https://godstale.mycafe24.com/?p=1178)

---

👈 Previous: [3. Verification Pipeline, Code Mode, Model Selection & Prompt Patterns](03-verification-and-prompt-patterns.md) · 👉 Next: [5. Anthropic Opus 5.5 Prompting: 12 Official Commandments](05-opus-5-5-prompting-12-commandments.md)
