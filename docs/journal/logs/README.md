# Session Logs

> Status: **Draft**  
> Visibility: **Public** (`/docs/journal/logs/README.md`)

One file per working session, written when the session is closed. The goal is to
know what was done, what was decided and where to pick up next time.

## Naming
`YYYY-MM-DD_<short_slug>.md`, for example `2026-12-18_docs_cleanup.md`.

Prompt records under `docs/journal/prompts/` use the same prefix, for example
`2026-12-18_ai_directory_generation.md`.

These two folders are the only places where a date in the filename is intentional:
the journal is chronological, so the date keeps entries sorted. If there are two
sessions (or prompts) on the same day, use different slugs.

## Template

```markdown
# Session: <short title>

> Date: YYYY-MM-DD

## Goal
What this session set out to do.

## Done
- Change or result, with links to files/commits.

## Decisions
- Decision and the reason behind it (promote to an ADR if it is architectural).

## Open / Next
- Pending item or question for the next session.

## Prompts used
- Link to the prompt under `docs/journal/prompts/`, if any.
```

## Logs
<!-- Newest first. Add one line per session. -->
