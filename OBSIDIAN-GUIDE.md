# Using DMs_Companion with Obsidian

**Obsidian** is your Dungeon Master screen (reading at the table, Graph View, backlinks, Canvas, tablet/mobile access). **DMs_Companion** is the AI Campaign Archivist that turns rough session notes, transcripts, and ideas into a clean, cross-linked, zero-hallucination Vault.

Both tools read and write the **exact same local folder** of `.md` files — no lock-in, no database export, and no Git required.

* Localised copies of this guide: [Italiano](locales/it/GUIDA-OBSIDIAN.md) · [British English](locales/en-gb/OBSIDIAN-GUIDE.md) · [Français](locales/fr/GUIDE-OBSIDIAN.md) · [Deutsch](locales/de/OBSIDIAN-ANLEITUNG.md)
* General installation and skill reference: [USAGE.md](USAGE.md)

---

## 1. How the Workflow Works (Dual-App on One Folder)

Obsidian is a local Markdown knowledge app; it does **not** include a built-in AI agent and does not natively read `AGENTS.md` or `.agents/skills/`. The clean, zero-compromise workflow uses **two apps pointing at the same Vault folder**:

1. **Obsidian** — open your campaign folder as a Vault to read sheets, browse the Graph View, collapse DM secrets at the table, and check dashboards.
2. **An Agent-Skills AI App** — open that **exact same folder** in **Antigravity**, **Cursor**, **VS Code + GitHub Copilot**, **Claude Code**, **OpenAI Codex**, **OpenCode**, or **Gemini CLI** to run all 14 Archivist skills (`init-world`, `session-minutes`, `character-dossier`, `step-by-step-audit`, etc.).

Every edit the Archivist writes to disk updates live inside Obsidian.

---

## 2. Quick Setup Without Git

1. Download the `DMs_Companion-LANGUAGE-HARNESS.zip` archive for your language and AI app from [GitHub Releases](https://github.com/Jollyproxi/DMs_Companion/releases) (or download a language branch ZIP from GitHub).
2. Extract the archive **including hidden folders** (`.agents/`, `.github/`, `.claude/`, `.codex/`) into the root of your Obsidian Vault folder (or an empty folder for a new world).
3. Open that folder in **Obsidian** (*Open folder as vault*) and open the **same folder** in your AI assistant.
4. Run `/init-world` (or ask the Archivist in chat to initialise your world) and choose **Level 1** or **Level 1 + 2** when asked about Obsidian support.

---

## 3. Level 1 — Obsidian-Ready (Default Compatibility)

When you enable **Level 1** during `init-world` (or configure Obsidian manually), three settings keep your Vault and the Archivist aligned:

| Setting | Value | Why |
| :--- | :--- | :--- |
| **Use `[[Wikilinks]]`** (`useMarkdownLinks: true`) | **OFF** | Keeps standard relative Markdown links `[Name](relative/path/file.md)` — supported natively by Obsidian Graph View, GitHub, and every AI tool. |
| **New link format** (`newLinkFormat`) | **Relative path to file** | Manual links you type in Obsidian match the Archivist's format. |
| **Excluded files** (`userIgnoreFilters`) | `.agents/`, `.github/`, `.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/DMs_Companion/` | Prevents AI configuration and guide files from cluttering Search, Backlinks, and Graph View. |

If `.obsidian/app.json` already exists in your Vault, `init-world` will **never overwrite** your existing preferences — it will only show you the recommended keys to merge.

---

## 4. Level 2 — Obsidian-Enhanced (Tabletop Upgrades)

If you opt into **Level 1 + 2**, the Archivist enables extra Obsidian-friendly conventions (recorded in your world's root `README.md`):

* **YAML Frontmatter (Properties) synced with `🛡️` badges**: Optional top-of-file properties (`type`, `verified`, `modified`, `status`, `faction`, `location`, `campaign`, `tags`) kept in sync with the visible `> 🛡️ *Verified: ... | Modified: ...*` badge so you can filter sheets with Obsidian **Bases** or **Dataview**.
* **Collapsible DM-Secret Callouts**: DM-only sections use `> [!warning]- DM Secret` (collapsed by default at the table in Obsidian, still readable on GitHub) while preserving `campaign-knowledge` labels.
* **Starter Dashboard (`OBSIDIAN_DASHBOARD.md`)**: Ready-to-use queries for unverified/post-audit sheets and NPCs by location or faction.
* **Mermaid & Markwhen**: Session-minute Mermaid hook diagrams render natively in Obsidian; generated Markwhen `.html` / `.svg` exports in `10_timeline/exports/` can be linked directly from Vault notes.

---

## 5. FAQ for Obsidian Users

* **Can I run the 14 skills *inside* Obsidian using a chat/RAG plugin?**
  Standard Obsidian chat/RAG plugins (such as semantic-search or Q&A plugins) are great for asking questions over notes, but they do **not** auto-discover or orchestrate `.agents/skills/*/SKILL.md` or `AGENTS.md`. To run the full multi-step interviews and notarial audits inside Obsidian's sidebar, you would need an agent-wrapper/terminal plugin backed by Claude Code, OpenCode, or a similar agent engine — otherwise the **Dual-App workflow** above gives you 100% of the toolkit with zero extra setup.
* **Can I sync my Vault to a tablet or phone for sessions?**
  Yes. Obsidian Sync, iCloud, Syncthing, or OneDrive sync the `.md` files as usual. Your AI assistant only needs to run on your computer when prepping or logging sessions.
* **Does `validate-structure` complain about `.obsidian/` or my Obsidian dashboard?**
  No. `.obsidian/`, `OBSIDIAN-GUIDE.md`, and `OBSIDIAN_DASHBOARD.md` are excluded from orphan-file warnings, and `validate-structure` can optionally flag stray `[[wikilinks]]` or YAML/`🛡️` date drift.
