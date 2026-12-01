# Antigravity Portable Configuration (`~/.gemini/antigravity`)

This directory holds your Antigravity runtime state, skills, MCP server configurations, hooks, and tool integrations.

---

## 1. Installed MCP Servers (`mcp_config.json` & `mcp/`)

### Configured in `mcp_config.json`
| Server | Transport / Command | Purpose |
| :--- | :--- | :--- |
| `21st` | HTTP (`https://21st.dev/api/mcp`) | 21st.dev UI component, theme, and video block tooling |
| `omniroute` | `npx omniroute --mcp` (`OMNIROUTE_BASE_URL=http://localhost:20128`) | Model routing, budget/resilience profiles, skills/plugins, Obsidian/Notion/corpus tools |
| `rea` | `npx -y rea-agents --mcp` | Reverse engineering & binary/web/mobile/firmware analysis (`rea`) |
| `claude-mem` | Node (`~/.claude/plugins/marketplaces/thedotmack/plugin/scripts/mcp-server.cjs`) | Persistent cross-session memory, corpus search, and observations |
| `headroom` | `/Users/ashu/.local/bin/headroom mcp serve` | Context compression & token optimization |
| `jiro` | HTTP (`https://mcp.jiro.build`) | Jiro build MCP server |
| `gsd` | `npx -y -p @opengsd/gsd-core gsd-mcp-server` | Get Shit Done (GSD) state & command orchestration |
| `obscura` | `/Users/ashu/.local/bin/obscura mcp --stealth` | Stealth headless browser automation & scraping |

### Additional MCP Tool Schemas in `mcp/`
- `chrome_devtools`
- `data-agent-kit` / `dak_dak-*` (`alloydb`, `bigquery`, `bigtable`, `bigtable-data`, `cloudsql`, `data-agent-kit`, `firestore`, `gcs`, `kc`, `notebook`, `spanner`, `spark`)
- `notebooks`

---

## 2. Plugins & Hooks

### Plugins (`~/.gemini/config/plugins/` & `plugin_data/`)
- **`coderabbit`** — CodeRabbit PR review, autofix, and Deep Scan security (`autofix`, `coderabbit-secure`, `code-reviewer` subagent)
- **`dak`** — Data Agent Kit (Google Cloud data services: BigQuery, AlloyDB, Cloud SQL, Spanner, Firestore, GCS, Spark, Bigtable)
- **`swarm`** — Multi-agent swarm coordination (`plugin_data/swarm`)

### GSD Core & Lifecycle Hooks (`settings.json`, `hooks/`)
- **GSD Core:** SDD phase planning, execution, verification, codebase mapping, and workstream management (`gsd-install-state.json`; executed via `@opengsd/gsd-core` MCP/NPX — `gsd-core/` is gitignored and not materialized locally).
- **Graphify Maps:** `graphify` CLI and `.planning/graphs/` are not installed locally; project topology and Graphify maps are maintained as Mermaid diagrams in [`../readme.md`](../readme.md), [`../BD-QUERIES/INDEX.md`](../BD-QUERIES/INDEX.md), and [`../CONVERSATIONS/INDEX.md`](../CONVERSATIONS/INDEX.md).
- **SessionStart Hooks:** `gsd-check-update.js`, `gsd-path-export.js`, `gsd-session-state.sh`
- **BeforeTool Hooks:** `gsd-prompt-guard.js`, `gsd-read-guard.js`, `gsd-workflow-guard.js`, `gsd-worktree-path-guard.js`, `gsd-agent-isolation-guard.js`, `gsd-write-guard.js`, `gsd-secret-read-guard.js`, `gsd-validate-commit.sh`
- **AfterTool Hooks:** `gsd-read-injection-scanner.js`, `gsd-graphify-update.sh`, `gsd-phase-boundary.sh`

---

## 3. Skills (`~/.gemini/config/skills/` — 696 installed)

Run `ls ~/.gemini/config/skills` to list all 696 skill directories (`antigravity/skills/` is gitignored and currently omitted locally). Major groups include:
- **GSD Workflows (`gsd-*`):** `gsd-plan-phase`, `gsd-execute-phase`, `gsd-verify-work`, `gsd-debug`, `gsd-map-codebase`, `gsd-quick`, `gsd-ship`, `gsd-code-review`, etc.
- **UI / Design / Animation:** `better-interface`, `better-accessibility`, `better-colors`, `better-layout`, `better-typography`, `better-ui`, `better-writing`, `frontend-design`, `frontend-patterns`, `build-design`, `framer-motion`, `threejs-*`, `remotion`, `hyperframes-*`, `beautiful-mermaid`, `slides`
- **Engineering & Testing:** `agentic-engineering`, `tdd`, `diagnosing-bugs`, `investigate-first`, `safe-refactor`, `surgical-patch`, `security-review`, `python-testing`, `cpp-testing`, `springboot-tdd`, `quarkus-tdd`, `perl-testing`, `fsharp-testing`
- **Caveman & Ponytail:** `caveman`, `caveman-review`, `caveman-commit`, `caveman-compress`, `ponytail-*`
- **BMAD Agents & Workflows (`bmad-*`):** `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-analyst`, `bmad-agent-ux-designer`, `bmad-code-review`, `bmad-brainstorming`
- **Understand (Knowledge Graph):** `understand`, `understand-chat`, `understand-dashboard`, `understand-diff`, `understand-domain`, `understand-explain`, `understand-figma`, `understand-knowledge`, `understand-onboard`
- **Media & Voice:** `video-toolkit`, `speech-to-text`, `text-to-speech`, `kling-official`, `bfl-api`, `grok-media`, `3d-asset-generation`

---

## 4. Local Binaries & Runtime State

- **`bin/`:** `agentapi` (Node v22 `node` lives in `~/.local/bin/node` -> `/Users/ashu/.local/node/node-v22.23.5-darwin-arm64/bin/node`).
- **`mcp/`:** Active cached schemas for `21st`, `gsd`, `obscura`, `omniroute`, `rea`, and 12 `dak_dak-*` servers.
- **`log/` & `conversation_summaries.db`:** Runtime CLI session logs (`cli-20261201_*.log`) and active conversation metadata (gitignored).

---

## 5. Portability Notes

If moving `~/.gemini/antigravity` to another machine or path:
1. Update hardcoded `/Users/ashu/...` paths in `settings.json` (hooks) and `mcp_config.json` (if present).
2. Ensure Node.js v22+, `npx`, `headroom`, `obscura`, and `omniroute` are installed on the target machine.
3. Also copy `~/.gemini/config/` if you want to preserve `coderabbit` and `dak` plugin definitions and `~/.gemini/config/skills/`.

---

## 6. Version History

### Version 1.0 (2026-11-30)
- Initial portable runtime inventory created during `KRUTKARSHPERSONAL` unification (`Version 2.1`).

### Version 1.1 (2026-12-01)
- **I (Input):** Observed runtime state in `antigravity/` and today's CLI logs (`cli-20261201_120350.log` through `152615.log`).
- **M (Mission):** Sync `antigravity/README.md` with actual present runtime directories (`mcp/`, `bin/`, `skills/` in `~/.gemini/config/skills/`, Graphify Mermaid map convention) without removing prior documentation.
- **E (Execute):** Updated Sections 2–5 with verified local paths/counts and appended `Version 1.1`.
- **T (Testing):** Verified `antigravity/mcp/` (17 directories), `antigravity/bin/` (`agentapi`), and `~/.gemini/config/skills/` (696 skills) match this document.
