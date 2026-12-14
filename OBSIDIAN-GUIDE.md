# Using DMs_Companion with Obsidian

**Obsidian** is your Dungeon Master screen (tabletop reading, Graph View, backlinks, Canvas, tablet/mobile access). **DMs_Companion** is the AI Campaign Archivist that turns rough session notes, transcripts, and ideas into a tidy, cross-linked, zero-hallucination Vault.

Both tools work on the **exact same local folder** of `.md` files — no lock-in, no proprietary export, and **no Git required**.

* General installation and 14-skill reference: [USAGE.md](USAGE.md)

---

## 1. How It Works (Dual-App on One Folder)

Obsidian is a local Markdown knowledge app: it does **not** include a built-in AI agent and does not natively read `AGENTS.md` or `.agents/skills/`. The cleanest, 100%-compatible workflow runs **two apps on the same Vault folder**:

1. **Obsidian** — open your campaign folder as a Vault to read sheets, browse Graph View, keep DM secrets collapsed at the table, and use dashboards.
2. **An Agent-Skills AI App** — open that **exact same folder** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode**, or **Gemini CLI** to run all 14 Archivist skills (`init-world`, `session-minutes`, `character-dossier`, `step-by-step-audit`, etc.).

Every edit the Archivist saves to disk updates live inside Obsidian.

---

## 2. Quick Setup Without Git

1. Download the `DMs_Companion-en-gb-<harness>.zip` package for your AI app from [GitHub Releases](https://github.com/Jollyproxi/DMs_Companion/releases) (or download the `en-gb` branch ZIP from GitHub).
2. Extract the archive **including hidden folders** (`.agents/`, `.github/`, `.claude/`, `.codex/`) into the root of your Obsidian Vault folder (or an empty folder for a new world).
3. Open that folder in **Obsidian** (*Open folder as vault*) and open the **same folder** in your AI assistant.
4. Run `/init-world` (or ask the Archivist in chat to initialise your world) and choose **Level 1** or **Level 1 + 2** when asked about Obsidian support.

---

## 3. Level 1 — Obsidian-Ready (Baseline Compatibility)

Enabling **Level 1** during `init-world` (or setting it manually in Obsidian) aligns your Vault with the Archivist through three settings:

| Setting | Value | Why |
| :--- | :--- | :--- |
| **Use `[[Wikilinks]]`** (`useMarkdownLinks: true`) | **OFF** | Keeps standard relative Markdown links `[Name](relative/path/file.md)` — supported natively by Graph View, backlinks, GitHub, and every AI tool. |
| **New link format** (`newLinkFormat`) | **Relative path to file** | Manual links typed in Obsidian match the Archivist's convention. |
| **Excluded files** (`userIgnoreFilters`) | `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` | Keeps AI service and guide files out of Search, Backlinks, and Graph View. |

If `.obsidian/app.json` already exists in your Vault, `init-world` will **never overwrite** your existing preferences — it only shows the recommended keys to merge.

---

## 4. Level 2 — Obsidian-Enhanced (Tabletop Upgrades)

If you opt into **Level 1 + 2**, the Archivist enables Obsidian-focused conventions (recorded in your world's root `README.md`):

* **YAML Frontmatter (Properties) synced with `🛡️` badges**: Optional top-of-file properties (`type`, `verified`, `modified`, `status`, `faction`, `location`, `campaign`, `tags`) kept in sync with the visible `> 🛡️ *Verified: ... | Modified: ...*` badge, ready for Obsidian **Bases** or **Dataview** tables.
* **Collapsible DM-Secret Callouts**: DM-only blocks use `> [!warning]- DM Secret` (collapsed by default at the table in Obsidian, still readable on GitHub) while preserving `campaign-knowledge` labels.
* **Starter Dashboard (`OBSIDIAN_DASHBOARD.md`)**: Ready-to-use queries for unvalidated/post-audit sheets and NPCs grouped by location and faction.
* **Mermaid & Markwhen**: Session-minute Mermaid hook diagrams render natively in Obsidian; generated `.html` / `.svg` exports in `10_timeline/exports/` can be linked directly from Vault notes.

---

## 5. FAQ for Obsidian Users

* **Can I run the 14 skills *inside* Obsidian with a chat/RAG plugin?**
  Standard Obsidian chat/RAG plugins are useful for Q&A over notes, but they do **not** auto-discover or orchestrate `.agents/skills/*/SKILL.md` or `AGENTS.md`. Running guided interviews and notarial audits inside Obsidian's sidebar requires an agent-wrapper/terminal plugin backed by Claude Code, OpenCode, or a similar agent engine; the **Dual-App workflow** above gives you 100% of the toolkit right away.
* **Can I sync my Vault to a tablet or phone for sessions?**
  Yes. Obsidian Sync, iCloud, Syncthing, or OneDrive sync `.md` files as usual; your AI assistant only needs to run on your computer during prep or post-session logging.
* **Does `validate-structure` warn about `.obsidian/` or `OBSIDIAN_DASHBOARD.md`?**
  No. `.obsidian/`, `OBSIDIAN-GUIDE.md`, and `OBSIDIAN_DASHBOARD.md` are excluded from orphan-file alerts, and when `.obsidian/` is present `validate-structure` can optionally flag stray `[[wikilinks]]` or YAML/`🛡️` date drift.
