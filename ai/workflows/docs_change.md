# Workflow: Documentation Change

> Status: **Draft**  
> Visibility: **Public** (`/ai/workflows/docs_change.md`)

The default path for any change under `docs/` beyond a trivial fix. One writer, one check, an independent look only when the change deserves it.

## Shape
```mermaid
flowchart LR
  A[Classify] --> B[Read governing + neighbouring docs]
  B --> C[Find every place the fact appears]
  C --> D[Edit]
  D --> E[verify.sh docs]
  E -->|errors| D
  E --> F{Contract, ADR,<br/>rename or restructure?}
  F -->|yes| G[Reviewer pass]
  F -->|no| H[Report]
  G --> H
```

## Steps
1. **Classify.** New document ([add_document](../skills/add_document.md)), edit, move or rename, ADR ([write_adr](../skills/write_adr.md)), or an inconsistency fix.
2. **Read** the governing documents ([context.md](../context.md) §3) and the neighbours of the one you change. If they disagree, report it instead of choosing.
3. **Find every place the fact appears.** Search all of `docs/` and `ai/` for the thing you are changing: a version, a path, an endpoint, an enum value, a document title. Update them together.
4. **Edit** following the conventions ([context.md](../context.md) §5): header block, snake_case names, numbered sections, Mermaid, concise.
5. **Verify** with `ai/tools/verify.sh docs`. No new errors, no new warnings.
6. **Independent look** ([reviewer](../agents/reviewer.md)) when the change touches the OpenAPI contract, an ADR, or moves or renames files. Skip it for prose fixes.
7. **Report** what changed, which other documents were touched for consistency, the check output, and anything you left alone on purpose.

## Delegation
Usually none: one writer is faster than coordinating. Split only when several documents change independently (one [docs_writer](../agents/docs_writer.md) per document, a `fast-light` profile is fine). The integrator then makes the shared edits (index, checklist, ADR list) and runs the check once over the whole set.

## Done when
`verify.sh docs` is clean for your change, every reference to what you changed agrees, and a stranger following the links from `docs/index.md` can reach the new or moved content.
