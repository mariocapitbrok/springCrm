# Workflow: Deliver a Feature

> Status: **Draft**  
> Visibility: **Public** (`/ai/workflows/deliver_feature.md`)

How to take a feature that spans contract, domain, adapters and tests from request to verified result, using several roles. The integrator is the assistant that owns the request.

Scale it down for small features: one implementer and a self-check is fine. The structure below is for work big enough that parallelism or independent review pays for itself.

## Shape
```mermaid
flowchart TD
  P[0. Preconditions] --> A[1. Plan and decisions<br/>architect]
  A --> H{Needs an ADR<br/>or owner decision?}
  H -->|yes| O[Owner decides] --> C
  H -->|no| C[2. Contract<br/>OpenAPI + ports + DTOs]
  C --> B1[3a. Domain + application]
  C --> B2[3b. Persistence adapter]
  C --> B3[3c. Web adapter + security]
  B1 --> I[4. Integrate + verify]
  B2 --> I
  B3 --> I
  I --> R[5. Independent review]
  R -->|findings| B1
  R --> D[6. Close out]
```

## Steps

**0. Preconditions.** Check the repository against the checklist: does a build exist, Compose, Flyway, profiles, JWT? Anything missing is its own task, usually serial and earlier. State it before planning the feature. The first feature (checklist §13) depends on §3–8.

**1. Plan and decisions** ([architect](../agents/architect.md), or you for small work). Produce the slice definition, the contract diff, the ports and DTO shapes, the migration plan, the test plan, and the list of decisions the owner must make ([context.md](../context.md) §6). Output: a plan ([planning.md](../planning.md) §3) and briefs.

**Checkpoint.** Anything ADR-worthy or listed as an open question stops here until the owner decides. Do not build on an assumption about JWT, money or the contract.

**2. Contract, serial.** Update the OpenAPI file and fix the port interfaces and DTO shapes. Verify with `ai/tools/verify.sh docs`. Everything after this step depends on it, so get a review of the contract if it is new or public.

**3. Build, parallel where safe** ([implementer](../agents/implementer.md) per slice, following [add_endpoint](../skills/add_endpoint.md)):
| Slice | Owns | Needs |
|---|---|---|
| 3a Domain + application | `<context>/domain`, `<context>/application`, unit tests | Contract |
| 3b Persistence adapter | `adapters/persistence`, Flyway migration, `@DataJpaTest` | Ports, domain types |
| 3c Web adapter + security | `adapters/web`, DTOs, `@WebMvcTest`, auth tests | Ports, DTO shapes |
If 3b and 3c would wait on 3a's types, sequence 3a first, or fix the type signatures in step 2. Each slice gets a [task_brief](../templates/task_brief.md) and returns a [handoff_report](../templates/handoff_report.md). Nobody edits another slice's files. Tests may be written from the contract by a different agent than the code's author.

**4. Integrate and verify.** Read the diffs; do not rely on the reports ([delegation.md](../delegation.md) §6). Resolve overlaps, write the E2E test, run `ai/tools/verify.sh`. Fix failures, or send them back with the failing output.

**5. Independent review** ([reviewer](../agents/reviewer.md)) for new endpoints and anything security-related. Give it the diff, the intent and the criteria, not the implementers' reasoning. Prefer a different model than the authors' ([models.md](../models.md) §3). Findings go back to the owner of the affected slice.

**6. Close out.** The OpenAPI file and the code agree; checklist items flipped to ✅; index updated; session log if the owner wants one ([close_session](../skills/close_session.md)). Report: what was built, what ran, what did not run (for example E2E without Docker), residual risks and open questions.

## Parallelism at a glance
| Parallel | Serial |
|---|---|
| Slices 3a, 3b and 3c once the contract and ports are fixed | Plan → decisions → contract |
| Test writing and implementation, from the contract | Integration, E2E, review |
| Independent features in different contexts | Anything touching `shared/` or the same migration sequence |

## Done when
The Definition of Done ([verification.md](../verification.md) §4) is met for every endpoint, `ai/tools/verify.sh` passes, an independent review has no open blockers, and the report is honest about what was not verified.
