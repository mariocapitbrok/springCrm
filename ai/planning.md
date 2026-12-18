# Planning

> Status: **Draft**  
> Visibility: **Public** (`/ai/planning.md`)

How to turn a request into work you can verify. Scale the ceremony to the task: most tasks need three lines of plan, a few need a page, and only architectural ones need a decision record first.

## 1. Size the task

| Size | Looks like | Planning needed |
|---|---|---|
| Trivial | Typo, broken link, one-line fix | None. Do it, run the docs check |
| Small | One document or one class, one concern | Two or three lines before editing: assumptions, what proves it done |
| Multi-step | Several files, layers or documents; anything with a prerequisite | A written plan (§3), checkpoints, a delegation decision ([delegation.md](delegation.md)) |
| Architectural | Changes a rule in ADR-0001 or architecture.md; adds a framework or dependency; alters the public contract or security model | An ADR first ([write_adr](skills/write_adr.md)). The owner accepts it before implementation starts |

When unsure between two sizes, take the larger one for anything hard to reverse (public contract, schema, security) and the smaller one for anything a revert would fix.

## 2. Questions to settle first
Skip the ones that are obvious. Write down the ones you cannot answer.

1. **Done condition.** What observable result means finished?
2. **Governing documents.** Which docs speak to this ([context.md](context.md) §3)? Do they agree? If not, report it.
3. **Place in the queue.** Is it a kickoff-checklist item or a plan milestone? Which earlier items does it depend on? The first feature (checklist §13) needs Docker (§3), profiles (§4), Flyway (§5), the skeleton (§6–7) and JWT (§8). Surface missing prerequisites; do not skip them.
4. **Blast radius and reversibility.** Which files, contexts, the shared kernel, the public contract, the DB schema? An applied migration is hard to undo.
5. **Open questions that apply** ([context.md](context.md) §6). If one blocks you, stop and ask.
6. **Independent parts.** What could run in parallel, and what must be serial?
7. **Verification.** What would convince a skeptical reviewer? See [verification.md](verification.md).

## 3. Plan shape (multi-step work)
Keep it in your reply or a scratch file. Commit a plan only if the plan is itself the deliverable, and then the documentation conventions apply.

```markdown
Goal:         one sentence, including why
Constraints:  rules that apply, with doc references
Steps:        1. <output> | owner: <me / agent> | verify: <how>
              2. ...
Checkpoints:  where a human should look before work continues
Decisions:    open questions needing the owner
```

## 4. Ordering heuristics for this project
- **Contract first.** The plan says OpenAPI-first. Settle the endpoint contract against api_guidelines before writing controllers.
- **Inside out.** Domain, then application ports, then adapters. Once the ports and DTO shapes are fixed, the adapters become independent and can be built in parallel.
- **Schema early.** Write the Flyway migration together with the domain model; run E2E last.
- **Thin vertical slice.** Prefer one endpoint through every layer over all layers for all endpoints.
- **Docs travel with the change.** OpenAPI, index links and checklist status are updated in the same change, not afterwards.

## 5. Stop and ask when
- Two documents disagree and the choice changes the design.
- The task needs a decision listed in [context.md](context.md) §6, or one an ADR should own.
- The work would touch `shared/` or another context than the one named.
- An action is irreversible or leaves the machine: push, publish an image, rotate secrets, delete files, apply a migration to a shared database.
- The scope has grown past what was asked. Finish the asked part, then propose the rest.

Asking costs a message. A wrong silent assumption in a contract or schema costs rework in every layer built on top of it.
