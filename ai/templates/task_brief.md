# Task brief: <short title>

<!--
Fill in and delete what does not apply. Link to documents instead of pasting them.
A brief is good when the delegate can start without asking you anything.
The lighter the model that will run it, the more explicit it should be (exact files,
exact commands, an example to imitate). See ai/delegation.md §4.
-->

## Goal
<One or two sentences: the outcome wanted, and why it matters.>

## Role
Follow `ai/agents/<name>.md`. Capability profile: `<profile from ai/models.md>`.

## Context
- Read first: <links with section numbers>
- Decisions already made: <list, or "none">
- Other work in flight: <who edits what, or "none">

## Scope
- **May change:** <paths>
- **Must not change:** everything else. In particular `docs/index.md`, `docs/crm_kickoff_checklist.md`, the ADR list in architecture.md §13 and the registry in `ai/README.md` belong to the integrator: report what should change there.
- **Non-goals:** <what looks related but is not part of this task>

## Constraints
<Rules that apply, each with a reference. For example: dependency rule (architecture.md §4), `/api/v1`, Problem+JSON, no new dependencies, no secrets.>

## Deliverable
<Files to produce or change. Return a report using `ai/templates/handoff_report.md`.>

## Verification expected
- Run: <commands, for example `ai/tools/verify.sh docs`>
- Also check: <extra criteria>
- Do not claim anything you did not run. List what could not be run and why.

## If blocked
Stop and report instead of guessing when: two documents conflict; a decision from `ai/context.md` §6 is needed; the contract looks wrong; the scope would have to grow.
