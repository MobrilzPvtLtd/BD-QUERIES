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

### GSD Core & Lifecycle Hooks (`settings.json`, `hooks/`, `gsd-core/`)
- **GSD Core (`gsd-core/`):** SDD phase planning, execution, verification, codebase mapping, and workstream management (`gsd-file-manifest.json`, `gsd-install-state.json`).
- **SessionStart Hooks:** `gsd-check-update.js`, `gsd-path-export.js`, `gsd-session-state.sh`
- **BeforeTool Hooks:** `gsd-prompt-guard.js`, `gsd-read-guard.js`, `gsd-workflow-guard.js`, `gsd-worktree-path-guard.js`, `gsd-agent-isolation-guard.js`, `gsd-write-guard.js`, `gsd-secret-read-guard.js`, `gsd-validate-commit.sh`
- **AfterTool Hooks:** `gsd-read-injection-scanner.js`, `gsd-graphify-update.sh`, `gsd-phase-boundary.sh`

---

## 3. Skills (`skills/` — 623 installed; `~/.gemini/config/skills/` — 696)

Run `ls ~/.gemini/antigravity/skills` to list all 623 skill directories. Major groups include:
- **GSD Workflows (`gsd-*`):** `gsd-plan-phase`, `gsd-execute-phase`, `gsd-verify-work`, `gsd-debug`, `gsd-map-codebase`, `gsd-quick`, `gsd-ship`, `gsd-code-review`, etc.
- **UI / Design / Animation:** `better-interface`, `better-accessibility`, `better-colors`, `better-layout`, `better-typography`, `better-ui`, `better-writing`, `frontend-design`, `frontend-patterns`, `build-design`, `framer-motion`, `threejs-*`, `remotion`, `hyperframes-*`, `beautiful-mermaid`, `slides`
- **Engineering & Testing:** `agentic-engineering`, `tdd`, `diagnosing-bugs`, `investigate-first`, `safe-refactor`, `surgical-patch`, `security-review`, `python-testing`, `cpp-testing`, `springboot-tdd`, `quarkus-tdd`, `perl-testing`, `fsharp-testing`
- **Caveman & Ponytail:** `caveman`, `caveman-review`, `caveman-commit`, `caveman-compress`, `ponytail-*`
- **BMAD Agents & Workflows (`bmad-*`):** `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-analyst`, `bmad-agent-ux-designer`, `bmad-code-review`, `bmad-brainstorming`
- **Understand (Knowledge Graph):** `understand`, `understand-chat`, `understand-dashboard`, `understand-diff`, `understand-domain`, `understand-explain`, `understand-figma`, `understand-knowledge`, `understand-onboard`
- **Media & Voice:** `video-toolkit`, `speech-to-text`, `text-to-speech`, `kling-official`, `bfl-api`, `grok-media`, `3d-asset-generation`

---

## 4. Local Binaries & Kept Tool Repos

- **`bin/`:** `agentapi`, `webm_encoder`, and symlinks to Node v22 (`node`, `npm`, `npx`, `corepack` -> `/Users/ashu/.local/node/node-v22.23.5-darwin-arm64/bin/`)
- **`scratch/` (kept tool repos):**
  - `obscura/`
  - `claude-mem/`
  - `omniroute/`

---

## 5. Portability Notes

If moving `~/.gemini/antigravity` to another machine or path:
1. Update hardcoded `/Users/ashu/...` paths in `settings.json` (hooks) and `mcp_config.json` (`claude-mem`, `headroom`, `obscura`).
2. Ensure Node.js v22+, `npx`, `headroom`, `obscura`, and `omniroute` are installed on the target machine.
3. Also copy `~/.gemini/config/` if you want to preserve `coderabbit` and `dak` plugin definitions and `~/.gemini/config/skills/`.
