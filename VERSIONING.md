# Versioning Policy

`DMs_Companion` uses explicit `vMAJOR.MINOR.FIX` tags following Semantic Versioning 2.0.0 principles, with [`VERSION`](VERSION) as the single source of truth.

---

## Version Format

* The [`VERSION`](VERSION) file at the repository root contains a single version string matching:
  `^v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)$` (for example, `v0.1.0` or `v1.2.3`).
* This format is validated automatically by [`.github/workflows/release-packages.yml`](.github/workflows/release-packages.yml) on pull requests, manual workflow runs, and pushes to `release`.
* **Pre-1.0 note**: While on `0.y.z`, the toolkit is in active initial development; minor releases may introduce structural refinements before `v1.0.0` stabilises the format.

---

## Increment Rules

* **MAJOR (`vX.0.0`)**: Breaking changes to the Ten-Tome world architecture, skill folder/naming contracts, master JSON schema, or harness entrypoint layout that require manual migration of existing campaign repositories.
* **MINOR (`v0.Y.0`)**: Backwards-compatible additions — new modular skills, new locales, new supported AI harnesses, new workflow channels, or significant enhancements to existing skills, templates, and prompts.
* **FIX (`v0.1.Z`)**: Backwards-compatible fixes and maintenance — translation corrections, broken Markdown links, prompt clarifications, agent sync updates, and CI/packaging fixes.

---

## Branching & Distribution Model

* **`main`**: Active development branch. Pushing changes under `locales/**` triggers [`.github/workflows/sync-language-branches.yml`](.github/workflows/sync-language-branches.yml) to publish each locale (`it`, `en-gb`, `fr`, `de`) to its standalone orphan branch.
* **`release`**: Protected promotion branch that triggers GitHub Release publication.

---

## Release Promotion Checklist

1. Ensure all four locales (`de`, `en-gb`, `fr`, `it`) are aligned and `python scripts/sync_agents.py --check` passes.
2. Update [`VERSION`](VERSION) on `main` to the next unused `vM.m.f` tag.
3. Move completed items in [`CHANGELOG.md`](CHANGELOG.md) from `## [Unreleased]` to `## [vM.m.f] - YYYY-MM-DD` and update the comparison links at the bottom of the file.
4. Open a GitHub pull request with **base** `release` and **compare** `main`, and merge using **Create a merge commit**.
5. Wait for [`.github/workflows/release-packages.yml`](.github/workflows/release-packages.yml) to validate [`VERSION`](VERSION), check that the tag does not already exist on `origin`, verify standalone agents, build and integrity-check all 28 ZIP packages (`4 languages × 7 harnesses`: Copilot, Antigravity, Codex, Claude Code, Cursor, OpenCode, Gemini CLI) via [`scripts/build_packages.py`](scripts/build_packages.py), and create the GitHub Release (`gh release create "$TAG" --title "$TAG" --target "$COMMIT" --generate-notes dist/*.zip`).
6. Sync `release` back into `main` if needed so merge history stays aligned.
