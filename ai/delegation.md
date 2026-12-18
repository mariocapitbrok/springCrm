# Delegation

> Status: **Draft**  
> Visibility: **Public** (`/ai/delegation.md`)

When to hand work to another agent, how to brief it, and how to take the result back. The assistant that owns the request is the **integrator**: it stays responsible for the outcome, whoever did the typing.

## 1. What "delegate" means here
Whatever your platform offers: a sub-agent, a separate session, another tool, a human, or **a separate pass by yourself** wearing the role from the agent file. The last option is always available. It loses parallelism but keeps the discipline: a brief, a bounded scope, a handoff report, and a check afterwards. Each delegate starts cold, so everything it needs must be in the brief or reachable from it.

## 2. Delegate when, and when not

| Delegate when | Do it yourself when |
|---|---|
| Parts are independent and can run in parallel | The task is small, or the brief would be as long as the work |
| Reading a lot would flood your context and you only need the conclusion | The parts are tightly coupled and need your accumulated context |
| You need fresh, independent eyes (review, second opinion) | A decision is still open: decide first, then delegate the doing |
| A cheaper or stronger model suits a part ([models.md](models.md)) | The delegate would need access you should not hand out (secrets, `docs/private/`) |

If delegating means writing the whole solution into the brief, just do the work.

## 3. Picking an agent

| Agent | Delegate to it for | Default profile |
|---|---|---|
| [architect](agents/architect.md) | Plans, boundaries, ADR drafts, resolving conflicting docs, decomposing into briefs | `deep-reasoning` |
| [implementer](agents/implementer.md) | Java/Spring/SQL for one context from a clear contract, with tests | `balanced-coding` |
| [reviewer](agents/reviewer.md) | Independent verification of a diff or document set | `deep-reasoning` |
| [docs_writer](agents/docs_writer.md) | New or changed documentation, index, checklist and journal upkeep | `fast-light` |

Profiles are defaults. Raise or lower them by the task ([models.md](models.md) §3).

## 4. Briefing
Use [task_brief](templates/task_brief.md). A brief is good when the delegate can start without asking you anything. It needs:

- **Goal and why**, so the delegate can make sensible small decisions.
- **Pointers, not pastes.** Link the documents and sections; do not copy them. The delegate reads the source, which cannot drift from the brief.
- **Scope.** Files it may change and, just as important, what it must leave alone.
- **Constraints.** The rules that apply, with references, plus decisions already made.
- **Deliverable and verification.** What to hand back ([handoff_report](templates/handoff_report.md)) and which commands must pass.
- **When to stop.** Blockers it should report instead of guessing. By default: any conflict between documents, any open question from [context.md](context.md) §6.

A brief says what and why. It does not dictate every step. Leave the approach to the delegate unless the model is light enough to need a worked example ([models.md](models.md) §3).

## 5. Splitting work safely
- **One writer per file.** Never let two delegates edit the same file.
- **Shared files belong to the integrator:** `docs/index.md`, `docs/crm_kickoff_checklist.md`, architecture.md §13 (ADR list), and the registry in `ai/README.md`. Delegates report what should change there. The integrator edits.
- **Natural seams here:** by bounded context; by document; by layer *after* ports and DTO shapes are agreed (domain+application, persistence adapter, web adapter); tests from the contract in parallel with the implementation.
- **Do not parallelize** contract design, ADR decisions or anything whose output another step needs as input. Those are serial.

## 6. Taking results back
A handoff report is a **claim**. Treat it that way.

1. Read the actual diff or files, not just the summary.
2. Run the checks yourself ([verification.md](verification.md)). Do not forward "tests pass" you did not see.
3. Compare against the brief: scope respected? Deviations explained?
4. Resolve what the delegate flagged (open questions, conflicts) or pass it to the owner.
5. Integrate: shared files, index, checklist status, cross-document consistency.

Effort tracks risk. A link fix from a light model needs the docs check. A security-relevant change needs an independent reviewer on top ([reviewer](agents/reviewer.md)).

## 7. When a delegate struggles
Fix the brief first (usually it is the problem), then retry once. If it fails verification again, change something else: a stronger profile, a smaller slice, or take the task yourself. Do not loop on the same instruction.
