# AI Assistant Guide

> Status: **Draft**  
> Visibility: **Public** (`/ai/README.md`)

How AI assistants plan, delegate and verify work in this repository. It is plain Markdown plus a few dependency-free scripts, with no platform-specific formats, so **any LLM or tool can use it**, and each agent can run on whichever model suits the job ([models.md](models.md)).

## Start here
1. Read [context.md](context.md): what the project is, which documents win, the rules that get broken first, and the open questions. Five minutes.
2. Find your task in the routing table and open what it names.
3. Use judgement. These files are defaults, not a script. Skip whatever does not earn its cost for the task in front of you.

## Routing table

| If the task is… | Start with |
|---|---|
| A typo, link or one-line fix | Just edit, then `ai/tools/verify.sh docs` |
| A new or changed document | [workflows/docs_change.md](workflows/docs_change.md), [skills/add_document.md](skills/add_document.md) |
| A decision that changes architecture, security or the public contract | [skills/write_adr.md](skills/write_adr.md), [agents/architect.md](agents/architect.md) |
| A new endpoint or the first feature | [workflows/deliver_feature.md](workflows/deliver_feature.md), [skills/add_endpoint.md](skills/add_endpoint.md) |
| Reviewing a change | [agents/reviewer.md](agents/reviewer.md) |
| Ending a working session | [skills/close_session.md](skills/close_session.md) |
| Large, vague or risky | [planning.md](planning.md) first |

## Core guides
- [planning.md](planning.md): size the task, settle questions, shape a plan, know when to stop and ask.
- [delegation.md](delegation.md): when to delegate, how to brief, how to split work, how to take results back.
- [verification.md](verification.md): what proves each kind of change, independent review, honest reporting.
- [models.md](models.md): capability profiles and model choice, so any LLM can fill any role.

## Registry
Everything under `ai/` is listed here. `tools/check_docs.py` fails when a file is missing from this registry.

### Agents (roles to delegate to)
| Agent | Use when | Profile |
|---|---|---|
| [architect](agents/architect.md) | Plans, boundaries, ADR drafts, conflicting docs | `deep-reasoning` |
| [implementer](agents/implementer.md) | Java/Spring/SQL for one context from a clear contract | `balanced-coding` |
| [reviewer](agents/reviewer.md) | Independent, read-only verification | `deep-reasoning` |
| [docs_writer](agents/docs_writer.md) | Docs, index, checklist and journal upkeep | `fast-light` |

### Skills (repeatable procedures)
| Skill | Use when |
|---|---|
| [add_document](skills/add_document.md) | Adding or moving a document under `docs/` |
| [write_adr](skills/write_adr.md) | Recording an architectural decision (including planned ADR-0002 and ADR-0003) |
| [add_endpoint](skills/add_endpoint.md) | Adding or changing a REST endpoint through every layer |
| [close_session](skills/close_session.md) | Writing the session log and, if useful, the prompt record |

### Workflows (several roles, in order)
| Workflow | Use when |
|---|---|
| [docs_change](workflows/docs_change.md) | Any documentation change beyond a trivial fix |
| [deliver_feature](workflows/deliver_feature.md) | A feature that spans contract, domain, adapters and tests |

### Templates
| Template | Use for |
|---|---|
| [task_brief](templates/task_brief.md) | Briefing a delegate |
| [handoff_report](templates/handoff_report.md) | A delegate's result |
| [review_report](templates/review_report.md) | A reviewer's findings |
| [adr](templates/adr.md) | A new ADR skeleton |

The session-log template lives in [docs/journal/logs/README.md](../docs/journal/logs/README.md); it is not duplicated here.

### Tools (scripts, Python 3 standard library and bash)
| Tool | Does |
|---|---|
| [verify.sh](tools/verify.sh) | One entry point: runs every check that applies right now |
| [check_docs.py](tools/check_docs.py) | Links, index reachability, file names, headers, consistency, OpenAPI, `ai/` registry |
| [check_boundaries.py](tools/check_boundaries.py) | Java imports against the dependency rule |
| [tools/README.md](tools/README.md) | Usage, severities, how to add a check |

## Principles
1. **`docs/` is the source of truth** (code, once it exists). `ai/` routes to it. Restate a rule only when an assistant would otherwise break it before opening the document, and link the source.
2. **Judgement over ceremony.** Match planning and verification to risk and reversibility.
3. **Delegate for a reason**: independence, parallelism, context isolation. Brief fully; verify what comes back.
4. **Evidence over assertion.** Report what you ran and saw, and what you did not.
5. **Surface, don't silently resolve**: conflicting documents, open questions, decisions that deserve an ADR.
6. **Stay in scope, and ask before anything irreversible or outward-facing**: push, publish, delete, apply a migration to a shared database. Commit only when asked.
7. **Model-agnostic.** Roles declare capability needs, not model names. Only [models.md](models.md) names models.

## Extending
- **New agent, skill, workflow, template or tool:** add the file, then add one row to the matching table above. For an agent, declare its `Capability profile` using a profile from [models.md](models.md). Run `ai/tools/verify.sh docs`: it checks that the file is registered, links resolve and names follow the project convention (lowercase `snake_case`).
- **New check:** see [tools/README.md](tools/README.md).
- **Keep it small.** Add a role only when work keeps needing the same scope, rules and output shape. Add a skill when you have done the same procedure three times. Prefer improving an existing file to adding one.
- **When a rule changes in `docs/`**, update the pointer here in the same change. If `ai/` and `docs/` disagree, `docs/` wins and `ai/` gets fixed.

## Wiring it into a specific platform
`ai/` is discovered by being pointed at. The repository root has two one-line pointers, [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md), both saying *"Before working in this repository, read ai/README.md."* Anything beyond that is platform-specific glue you can add if you want it.

- **Any assistant:** tell it to read `ai/README.md` first.
- **Other auto-loaded instruction files** (an IDE rules file, for example): copy the same one-liner. Keep the content in `ai/`, never in the root files, so there is one source of truth.
- **Native sub-agent or skill registries:** if your platform has them, create a thin wrapper per role whose body is *"Follow ai/agents/<name>.md"*. The wrapper is also the place to pin a model from [models.md](models.md). Never copy the role text into the wrapper.
- **No delegation primitive:** run each role as a separate pass ([delegation.md](delegation.md) §1).
- **No shell:** skip `tools/`, do the manual checks in [verification.md](verification.md) §2, and say so in your report.
- **Chat-only model:** the human pastes [context.md](context.md), the agent file and a filled-in [task brief](templates/task_brief.md), and runs commands on its behalf.
