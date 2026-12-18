# Model Selection

> Status: **Draft**  
> Visibility: **Public** (`/ai/models.md`)

Everything in `ai/` is written to work with any LLM that can follow written instructions. Agents are defined by what they **need**, not by which model runs them. This file is the only place in `ai/` where a specific model may be named.

## 1. Capability profiles

| Profile | What it means | Typical work in this repo |
|---|---|---|
| `deep-reasoning` | Strongest reasoning you have; slower and costlier is acceptable | Architecture decisions, ADR option analysis, security-sensitive review, resolving conflicting docs, decomposing a milestone |
| `balanced-coding` | Reliable code generation and instruction following at moderate cost | Implementing a layer from a clear brief, writing tests, multi-file edits |
| `fast-light` | Cheap and quick; weaker with ambiguity | Mechanical doc edits, link and rename fixes, formatting, running checks and summarizing output, drafting session logs |
| `long-context` | A large context window matters more than depth | Auditing every doc for one inconsistency, reviewing a big diff, repo-wide searches |

A profile describes the *task*, not a ranking of vendors. Each agent declares its default profile in its header.

## 2. Mapping (owner-maintained)

Fill this in with the models and providers you can actually use. List several in order of preference if you like. `platform default` means the role runs on whatever model the current session uses, which is always a valid choice.

| Profile | Model(s) | Notes |
|---|---|---|
| `deep-reasoning` | platform default | |
| `balanced-coding` | platform default | |
| `fast-light` | platform default | |
| `long-context` | platform default | |

Put restrictions in *Notes* (for example, "no private docs", "local only"). Content from `docs/private/` and anything resembling a secret must only go to models the owner has approved for it.

## 3. Choosing a model for a delegated task

- **Start from the agent's profile, then adjust by the task.** Higher ambiguity or blast radius (public contract, security, schema) raises the profile. Mechanical, well-specified work lowers it.
- **Match the brief to the model.** The lighter the model, the more explicit the brief should be: exact files, exact commands, an existing example to imitate. A strong model can be told the goal and the constraints.
- **Prefer an independent reviewer.** For risky changes, review with a different model than the author, ideally a different family: their mistakes correlate less. With only one model available, use a fresh session that gets the diff and the criteria but not the author's reasoning.
- **Escalate on evidence, not on hunches.** Move up a profile (or take the task over) when a delegate fails verification twice, returns a report that does not match its diff, or asks for decisions the brief should have settled.
- **Spend where mistakes are expensive and hard to detect.** A broken link is caught by `tools/check_docs.py` and can use `fast-light`. A wrong JWT design is not caught by anything, so it gets `deep-reasoning` plus an independent review.

## 4. What a model needs to use this directory

- **Minimum:** read Markdown files and follow them. A chat-only model works if a human pastes in [context.md](context.md), the relevant agent file and a filled-in [task brief](templates/task_brief.md), and runs commands for it.
- **Better:** read/search/edit files and run shell commands, so it can use `tools/` and produce evidence.
- Agent and skill files use plain verbs (read, search, edit, run) and no platform-specific tool names, so they transfer between platforms unchanged.

## 5. Platforms without per-role model choice

If the platform runs every role on one model, still follow the roles as separate passes (see [delegation.md](delegation.md) §1) and keep the handoff reports. The structure helps even when the model is the same.
