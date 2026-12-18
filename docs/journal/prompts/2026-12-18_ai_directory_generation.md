# Prompt: AI assistant directory

> Status: **Reconstructed** (consolidated from the original request and two follow-up messages, with the outcomes made explicit)  
> Visibility: **Public** (`/docs/journal/prompts/2026-12-18_ai_directory_generation.md`)

## Purpose
A single prompt that should regenerate the `ai/` directory and the root pointer files
(commit `8811662`): [ai/README.md](../../../ai/README.md), the three core guides, model
selection, agents, skills, workflows, templates, and the verification tools.

## Notes
- The original request was short and deliberately open-ended: inspect the repository, then
  choose the structure, formats and level of detail. Two follow-ups were added later:
  **model-agnostic** (any LLM can use it; agents may run on whichever model suits them) and
  **root pointers** (`AGENTS.md` and `CLAUDE.md`).
- This version merges all three and keeps the "inspect first, then decide" spirit. The
  **Structure** section records what the first run produced. It is a starting point, not a
  requirement: a different repository should lead to a different structure.
- The **Consistency rules** and **Process** sections are additions. They capture what
  made the result trustworthy: the tools were tested against deliberately broken input, they
  ran clean on the real repository, and a false positive on the existing docs (`/api/v{n}`
  placeholder) had to be fixed.
- Run it against the commit before `8811662` (`011d23f`) to get comparable output. On a
  repository that already has `ai/`, it should extend rather than overwrite.
- Findings the first run reported but did not fix, because they were out of scope: the plan
  and the kickoff checklist lack the Status/Visibility header block, and `docs/index.md` does
  not link to `ai/`. The open questions it found in the docs are recorded in
  [ai/context.md](../../../ai/context.md) §6.

## Prompt

```text
You are a senior engineer setting up a repository for AI-assisted work. Create an
`ai/` directory that helps AI assistants plan, delegate and verify work in this
project, across different AI platforms and different LLMs.

## Before designing anything
Inspect the repository: its documentation, conventions, workflows and current state
(is there code, a build, CI?). Base every choice on what you find. Do not assume a
platform, a tool set or a model.

## Goals
- Assistants keep their judgement: how to approach each task, when to delegate, what
  verification it needs. Give defaults and decision criteria, not a rigid script.
- Consider agents, skills, workflows, templates and tools. Include one only where it
  serves a clear purpose for this project.
- Build on the project's existing conventions (file naming, header blocks, index policy,
  commit style, consistency rules).
- Easy to discover, use and extend.

## Portability and model-agnosticism
- Plain Markdown plus dependency-free scripts (Python 3 standard library, bash). No
  platform-specific formats. Use plain verbs (read, search, edit, run), never a
  platform's tool names.
- Agents declare a capability profile (`deep-reasoning`, `balanced-coding`,
  `fast-light`, `long-context`), never a model. One file, `ai/models.md`, maps profiles
  to models, ships as "platform default", and is the only file that may name a model.
- It must work for a chat-only model (a human pastes context, the agent file and a
  brief, and runs commands) and on platforms without sub-agents (roles run as separate
  passes).
- Say how to choose a model per task: match brief detail to model strength, prefer an
  independent reviewer on a different model, escalate on evidence rather than hunches,
  spend on tasks where mistakes are costly and hard to detect.

## Structure (adapt it to what the repository suggests)
- README.md: entry point with a routing table (task -> files), core guides, a registry
  listing every file under ai/, principles, how to extend, and how to wire it into
  specific platforms.
- context.md: project snapshot that points to the documentation instead of restating it;
  a precedence order for conflicting documents; the rules assistants break first;
  documentation conventions; open questions found in the docs (reported, not resolved).
  State that the repository's current state must be checked, not trusted.
- planning.md, delegation.md, verification.md: size the task and know when to stop and
  ask; when and how to delegate, brief, split work and take results back (a handoff
  report is a claim to verify); what proves each kind of change, independent review,
  honest reporting (ran / not run / residual risk).
- models.md: profiles, owner-maintained mapping, selection guidance.
- agents/: architect, implementer, reviewer (independent, read-only), docs_writer. Each
  gives: capability profile, use when / do not use for, what to read first, what it may
  and may not do, approach, output, verification, when to escalate.
- skills/: add_document, write_adr (including the planned ADRs; status starts as
  Proposed, only the owner accepts), add_endpoint (contract first, through every layer),
  close_session (applies the journal's own template without duplicating it).
- workflows/: docs_change, deliver_feature (plan, decisions checkpoint, serial contract,
  parallel slices, integration, independent review, close-out).
- templates/: task_brief, handoff_report, review_report, adr (mirrors the existing ADR).
- tools/: verify.sh as the single entry point; check_docs.py (links, index
  reachability, file names, headers, consistency, OpenAPI 3.1 structure, ai/ registry,
  capability profiles, model names outside models.md); check_boundaries.py (Java imports
  against the dependency rule, wherever the code lives); a README with severities and how
  to add a check. ERROR only when a failure is unambiguous; WARN for convention drift.
- Root: AGENTS.md and CLAUDE.md, one line each, pointing to ai/README.md.

## Conventions for every file under ai/
- Follow the project's documentation conventions: lowercase snake_case names, no
  timestamps (journal logs and prompt records are the exception: they carry a
  YYYY-MM-DD_ prefix), Status/Visibility header block, concise, Mermaid for diagrams.
- Link to the documentation instead of copying it. If ai/ and docs/ disagree, docs/ wins.
- Do not reference files that do not exist. Mark planned ones as "(planned)".

## Consistency rules (resolve these now, not later)
- Every file under ai/ is registered in ai/README.md, and the checker enforces it.
- Only ai/models.md names models; the checker warns elsewhere.
- Do not invent facts about the project. Mark unknowns, and put contradictions between
  documents in the open questions instead of choosing silently.
- The tools must report zero errors on the real repository and no false positives on the
  existing documents. Warnings that already exist are reported, not fixed.

## Scope
Create files only under ai/, plus AGENTS.md and CLAUDE.md at the repository root.
Do not edit docs/. List anything outside that scope that would help (for example a link
from docs/index.md) as a suggestion for the owner.

## Process
1. Inspect the repository and read every document.
2. Design the structure and write the files, tools first so they can be tested.
3. Test the tools against deliberately broken copies kept in a scratch directory: a
   broken link, an orphaned document, a timestamped file name, an unregistered ai/ file,
   an unknown profile, a model name outside models.md, an invalid OpenAPI root key, an
   unresolved $ref, a 4xx without Problem+JSON, and a Java fixture with domain,
   application, cross-context and shared-kernel violations.
4. Run the tools on the real repository and fix false positives.
5. Finish with the directory tree, the main design choices, and a dry-run demonstration
   of how an assistant would use it for a real task in this repository. State what was
   not verified (for example the Gradle step when no wrapper exists).
6. Commit only when asked.
```
