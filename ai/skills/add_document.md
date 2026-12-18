# Skill: Add a Document

> Status: **Draft**  
> Visibility: **Public** (`/ai/skills/add_document.md`)

Add, move or rename a document under `docs/` so it follows the project's conventions and stays reachable.

## Use when
Creating a new document, or moving or renaming an existing one. For edits inside an existing document, [docs_change](../workflows/docs_change.md) is enough.

## Procedure

1. **Decide where it goes.**
   - Architecture, API, decisions, OpenAPI → `docs/architecture/` (ADRs in `adrs/`, specs in `openapi/`).
   - Cross-cutting guides and plans → `docs/`.
   - History → `docs/journal/` (logs and prompts; see [close_session](close_session.md)).
   - Sensitive or exploratory → `docs/private/` (git-ignored), linked only from `docs/private/index.md`. Stop here and skip the index steps.
2. **Name it.** Lowercase `snake_case`, no timestamps (`api_guidelines.md`). ADRs are `adr_NNNN_slug.md`. The one exception is the journal: logs and prompt records take a `YYYY-MM-DD_` prefix (see [close_session](close_session.md)).
3. **Write it** with the header block under the title:
   ```markdown
   > Status: **Draft**  
   > Visibility: **Public** (`/docs/<path>`)
   ```
   Number sections in architecture, API and ops style documents. Use Mermaid for diagrams. Be concise.
4. **Link it from `docs/index.md`** in the matching group, in the same change. A document the index cannot reach breaks the Index Policy.
5. **Make cross-references real.** Use relative links to files that exist. If you must mention something not yet written, say "(planned)" in the text, as the existing docs do.
6. **Close the loop.**
   - If the document fulfils a [kickoff checklist](../../docs/crm_kickoff_checklist.md) item (for example `getting-started.md` in §2), flip 🔲 to ✅.
   - If it supersedes or renames something, search `docs/` and `ai/` for the old name or path and update every reference.
7. **Verify:** `ai/tools/verify.sh docs`.
8. **Commit only if asked:** one document per commit, short imperative subject (`Add getting started guide`).

## Moving or renaming
Use `git mv` so history follows. Search for the old path across `docs/` and `ai/` and fix every link. The commit "Move docs into architecture/ folder and fix index links" is the pattern: move, then repair links in one change.

## Pitfalls
- Referencing `docs/private/index.md`, `getting-started.md`, `adrs/README.md` or `make` targets as if they exist. They are planned, not present.
- Putting the date in the file name. Only session logs carry one.
- Updating the index but not the document's own cross-links, or the reverse.
