# Skill: Close a Session

> Status: **Draft**  
> Visibility: **Public** (`/ai/skills/close_session.md`)

Leave a record of what happened so the next session, human or AI, can pick up where this one stopped. The format belongs to the journal; this skill says when and how to apply it.

## Use when
The owner asks for it, or a session made decisions, left work half-done or produced a prompt worth keeping. Skip it for a trivial one-off edit. Never log a session on your own if the owner has not asked and nothing durable happened.

## Procedure
1. **Name the file** `docs/journal/logs/YYYY-MM-DD_slug.md` using the **actual current date** (run `date +%F`), for example `2026-12-18_ai_directory.md`. Two sessions on one day need different slugs. Dates in file names are allowed only for the journal (logs and prompts), and required there.
2. **Fill the template** from [docs/journal/logs/README.md](../../docs/journal/logs/README.md): Goal, Done (with links to files or commits), Decisions (with reasons), Open / Next, Prompts used. Do not copy the template into this repository twice; that file is its home.
3. **Promote architectural decisions** to an ADR ([write_adr](write_adr.md)) instead of leaving them in the log.
4. **Register the log.** Add one line at the top of the *Logs* list in the logs README (newest first). The logs are reachable from the index through that README.
5. **Prompts.** If a prompt would regenerate or extend the work, save it as `docs/journal/prompts/YYYY-MM-DD_slug.md` (same date rule as the log) following [2026-12-18_crm_docs_set_generation.md](../../docs/journal/prompts/2026-12-18_crm_docs_set_generation.md): Purpose, Notes, Prompt. Mark it `Original` or `Reconstructed`, and link it from the index and the log.
6. **Keep secrets out.** Sensitive context goes in `docs/private/`, not in a public log.
7. **Verify:** `ai/tools/verify.sh docs`.

## Writing a good log
Short and factual: what a stranger needs to continue. Prefer "Decided X because Y" to a transcript. List unfinished work as concrete next steps, and list open questions as questions.
