# Verification

> Status: **Draft**  
> Visibility: **Public** (`/ai/verification.md`)

How to decide what proves a change is correct, get that proof, and report it honestly. Verification effort should match the risk and the cost of being wrong, not a fixed ritual.

## 1. Principles
- **Run it, don't infer it.** "Should work" is not evidence. A command you ran and its output are.
- **Proportional.** Cheap automated checks always; independent review where mistakes are costly and hard to spot (contracts, security, schema, boundaries).
- **Say what you did not verify.** Unrun checks and unreviewed areas go in the report, with the reason (no Docker, no network, no tool).
- **Never paper over a failure.** Do not weaken a test, skip a check or edit expected output to get green. Report it.

## 2. The default entry point
```bash
ai/tools/verify.sh            # docs checks + (when code exists) boundaries + ./gradlew check
ai/tools/verify.sh docs       # documentation only, seconds
ai/tools/verify.sh code       # boundaries + Gradle only
```
Details and exit codes: [tools/README.md](tools/README.md). Warnings that already exist in the repository are not caused by your change; do not add new ones.

No shell? Do the checks by hand: open every link you added, check the index and registry, read the OpenAPI against the API guidelines. Say in your report that the tools did not run.

## 3. What to verify, by kind of change

| Change | Verify with | Independent review? |
|---|---|---|
| Prose in `docs/` | `verify.sh docs`; reread the rendered structure; grep the whole `docs/` for any fact you changed (Java version, paths, endpoint names) | Only for restructures and renames |
| New or moved document | `verify.sh docs` (links, index reachability, names, header) | No |
| OpenAPI contract | `verify.sh docs` (3.1 structure, `$ref`s, Problem+JSON on 4xx/5xx, `/api/v1`); compare with api_guidelines §14 | **Yes**: it is the public contract |
| ADR | Required sections present; alternatives are real; architecture.md §13 and index updated | **Yes**, and the owner accepts |
| Domain or application code | Unit tests; `check_boundaries.py` | If it changes an invariant |
| Adapter code (web, persistence) | Slice tests: happy path plus at least two error paths; mapper tests | If it exposes a new endpoint |
| Flyway migration | Applies on an empty DB and on top of the previous version; no edit to an applied migration; E2E still passes | **Yes** for destructive changes |
| Security (JWT, roles, validation, config) | Negative tests for 401 and 403; no secret or token in logs, docs or config; every `/api/**` route protected | **Yes**, always |
| Build, Docker, CI, profiles | `./gradlew check`; `docker compose up` reaches healthy; env vars documented in ops.md | If CI publishes anything |
| `ai/` itself | `verify.sh docs` (registry, profiles, no model names outside `models.md`) | No |

## 4. Endpoint Definition of Done
Merges the plan's Definition of Done with api_guidelines §14. Use it as a checklist in briefs and reviews.
- [ ] Contract in OpenAPI first, with examples, under `/api/v1`
- [ ] DTO validation (Bean Validation); unknown enum values rejected
- [ ] Domain invariants enforced in the domain, not only in the DTO
- [ ] Correct status codes (200, 201 + `Location`, 204, 400, 401, 403, 404, 409, 422)
- [ ] Errors are Problem+JSON; no stack traces or internal ids leak
- [ ] Pagination and sorting where it returns a collection (1-based `page`)
- [ ] ETag / `If-Match` for single resources that can be updated
- [ ] Secured with JWT; roles enforced
- [ ] Unit and slice tests: at least 1 happy path and 2 error paths
- [ ] Pagination performance checked; no N+1
- [ ] OpenAPI and code agree; index and checklist updated

## 5. Independent verification
The author is a poor sole verifier of their own work. Bring in the [reviewer](agents/reviewer.md) when the table above says so, and give it:
- the diff or file list, the intent in one paragraph and the criteria to apply;
- **not** the author's reasoning or conclusions. That anchors the reviewer on the author's blind spots.

For risky changes, prefer a different model than the author's ([models.md](models.md) §3). If no second model or session exists, a separate pass with the reviewer file and a fresh read of the diff is the fallback. The reviewer reports findings; the integrator or implementer fixes them.

## 6. Reporting
Every handoff and final answer states:
- **Ran:** command, result (pass, fail, counts).
- **Not run:** what and why.
- **Residual risk:** what a reader should still double-check.

State a completed, verified result plainly. State a failure just as plainly, with the output.
