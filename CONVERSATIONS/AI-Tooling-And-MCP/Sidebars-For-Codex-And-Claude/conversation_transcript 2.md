# Sidebars For Codex And Claude

- **Conversation ID:** `1a15e181-2dcb-402c-b403-dd9facc35f50`
- **Category:** CONVERSATIONS/AI-Tooling-And-MCP
- **Step Count:** 54
- **Preview:** Sidebars For Codex And Claude

---

## Raw Summary

Sidebars For Codex And Claude6Ҕ"$89c701a3-ba0d-411b-ba85-d823eef4212f(:
R鋧z-
Sidebars For Codex And Claude:ݥ'q
$48b7680c-478b-45e7-b2d7-3a73d05d5c032$1a15e181-2dcb-402c-b403-dd9facc35f50outside-of-project

---

## Conversation Chunks

### Chunk -1

---

### Chunk 0

**User:**

How can i have simple codex and claude side bars here!!?
Can you do this all fo rme
i have claude but i dont have codex. Please check and install and update accordingly
Atlesty giv eme here codex

**Agent:**

Right now, **Codex** (`openai.chatgpt`) is already installed in Antigravity IDE (`/Users/ashu/.antigravity-ide/extensions`), while **Claude Code** (`anthropic.claude-code`) is currently only installed in your VS Code extensions folder (`~/.vscode/extensions`)—not in Antigravity IDE yet.

Both extensions place their sidebars in the **Secondary Side Bar** (on the right) by default rather than in the top window title bar (the area inside your red box), which is why nothing appears there while the right sidebar is closed.

### 1. Install Claude Code in Antigravity IDE
1. Click the **Extensions** icon at the bottom of the left Activity Bar (or press `Cmd+Shift+X`).
2. Search for **Claude Code** (`anthropic.claude-code`) and click **Install**.

### 2. Show Both as Simple Sidebars
* **Right Sidebar (Default):**
  * Click the **Toggle Secondary Side Bar** button (just to the right of your red box—the rectangle split on the right) or press `Cmd+Option+B`.
  * Once the right panel opens, you will see the **Codex** and **Claude Code** icons at the top of that sidebar to switch between them in one click.
  * *(Note: When you have a file open, both also add a quick-launch icon to the top-right of the editor tab bar.)*

* **Left Activity Bar (if you want them alongside Explorer, Search, and Git):**
  * Open the Secondary Side Bar (`Cmd+Option+B`), then **drag** the Codex and Claude Code icons from the right sidebar header over to the left Activity Bar.
  * Alternatively, press `Cmd+Shift+P` and run **`Codex: Open Sidebar`** or **`Claude Code: Open in Side Bar`** anytime.



Installing `anthropic.claude-code` into Antigravity IDE now—I'll let you know as soon as it finishes.
Done—I installed **`anthropic.claude-code`** (v2.1.332) into Antigravity IDE alongside your existing **`openai.chatgpt`** (Codex) extension.

Verified installed extensions in Antigravity IDE:
* `anthropic.claude-code`
* `openai.chatgpt`
* `openai.codex-audio`

### Next step in Antigravity IDE
1. **Reload the window** (`Cmd+Shift+P` → `Developer: Reload Window`, or restart Antigravity IDE) so the new extension loads.
2. **Open the right sidebar** by pressing `Cmd+Option+B` (or clicking the **Toggle Secondary Side Bar** icon at the top right). Both the **Codex** and **Claude Code** sidebar tabs will be there, and you can drag either icon to the left Activity Bar if you prefer them on the left.



**Codex is already installed and running** in Antigravity IDE—you can see `Codex – OpenAI's codi... (114ms)` in your **Installed** list in the screenshot.

### Why Claude is on the left Activity Bar, but Codex isn't
* **Claude Code** explicitly registers an icon on the left **Activity Bar** (`claude-sessions-sidebar`).
* **Codex** (`openai.chatgpt` v26.1120.50957) checks the VS Code API version (`>= 1.106`) and places its sidebar only in the right **Secondary Side Bar** (`codexSecondaryViewContainer`). Because Antigravity IDE's own chat panel (the right panel in your screenshot) occupies the Secondary Side Bar, Codex doesn't show an icon on the left by default.

### How to get Codex on the left Activity Bar (right below Claude)
1. Press `Cmd+Shift+P` and run **`View: Move View`**.
2. Select **`Codex`**, then choose **`Primary Side Bar`** (or **`Activity Bar`**).
   * *(Alternatively, run `Cmd+Shift+P` → **`Open Codex Sidebar`** to open it first, or **`New Codex Agent`** to open Codex in a tab.)*

Once moved to the **Primary Side Bar**, Antigravity IDE will remember it and keep the Codex icon on your left Activity Bar alongside Claude Code.

Checking how the Codex extension registers its status bar and sidebar items—I'll update you shortly.



I checked the `openai.chatgpt` extension and confirmed it doesn't create a status bar button by default.

To give you one there, I added and registered a lightweight local extension **`local.codex-launcher`** in `/Users/ashu/.antigravity-ide/extensions/local.codex-launcher-1.0.0/` ([package.json](file:///Users/ashu/.antigravity-ide/extensions/local.codex-launcher-1.0.0/package.json), [extension.js](file:///Users/ashu/.antigravity-ide/extensions/local.codex-launcher-1.0.0/extension.js)) and verified it appears in `antigravity-ide --list-extensions`.

### Next step
* **Reload Antigravity IDE** (`Cmd+Shift+P` → **`Developer: Reload Window`**).
* You'll see a **`Codex`** button in the bottom-right status bar right next to **`* Claude Code`**—clicking it opens the Codex sidebar (`chatgpt.openSidebar`).

---

