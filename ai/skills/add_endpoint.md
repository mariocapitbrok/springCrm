# Skill: Add or Change an Endpoint

> Status: **Draft**  
> Visibility: **Public** (`/ai/skills/add_endpoint.md`)

Take one REST endpoint through every layer, contract first, so the code, the OpenAPI file and the tests agree.

## Use when
Adding or changing an endpoint (for example `POST /api/v1/deals`, the first feature in checklist §13). The multi-agent version of this is [deliver_feature](../workflows/deliver_feature.md); this file is the technical checklist for the slice itself.

## Prerequisites
A project that builds, a database path (Compose and Flyway) and the security setup the endpoint needs. If these do not exist yet, the work is checklist §1–8, not this skill. Report which are missing ([context.md](../context.md) §2 and §6).

## Procedure

### 1. Contract
- Edit `docs/architecture/openapi/<resource>.yaml` (the deals stub is the model). Follow [api_guidelines.md](../../docs/architecture/api_guidelines.md): resource naming (§3), methods and status codes (§4), Problem+JSON (§5), pagination (§6), ETags (§7).
- Include examples and every error response the endpoint can return.
- Resolve open contract questions before coding: money precision, the shape of action endpoints ([context.md](../context.md) §6).
- Verify with `ai/tools/verify.sh docs` (OpenAPI structure).

### 2. Domain
- Aggregate, value objects and invariants in `<context>/domain/`, pure Java. Domain events if the checklist calls for them.
- Unit tests for the rules, including the failures.

### 3. Application
- Ports in `<context>/application/` (repository, use cases) and the services that implement the use cases. The transaction boundary lives here ([context.md](../context.md) §6, question 2).
- Unit tests with in-memory fakes of the ports.

### 4. Persistence adapter
- A **new** Flyway migration `V<n>__<description>.sql`. Never edit one that has been applied.
- JPA entity and Spring Data repository implementing the port; mapper between entity and domain. No JPA types escape the adapter.
- `@DataJpaTest` against Postgres (Testcontainers) with Flyway enabled.

### 5. Web adapter
- Controller, request and response DTOs (records) with Bean Validation, mapper, Problem+JSON error handling.
- `201` returns a `Location` header. Pagination: API `page` is **1-based**, Spring Data's `Pageable` is 0-based, so convert here and return the `content` + `page` envelope.
- `@WebMvcTest`: one happy path and at least two error paths (the Definition of Done).

### 6. Security
- Routes under `/api/**` need a valid JWT; enforce roles at the controller or method.
- Tests for `401` (no or bad token) and `403` (insufficient role). No tokens in logs.

### 7. End to end
- `@SpringBootTest` with a Postgres Testcontainer proving the flow (for deals: create → query → advance). Needs Docker.

### 8. Close the loop
- Springdoc output and the OpenAPI file in `docs/` agree. Diff them.
- Flip the checklist item to ✅, update the index if a file was added.
- Run `ai/tools/verify.sh`, then [reviewer](../agents/reviewer.md) for new endpoints. Work through the Definition of Done in [verification.md](../verification.md) §4.

## Splitting between agents
Steps 1 and 3 (the ports) are serial and decide everything after them. Once the ports and DTO shapes are fixed, steps 2–3, 4 and 5 touch different packages and can run in parallel. Tests can be written from the contract by someone other than the author of the code.

## Pitfalls
- JPA or Spring annotations in `domain/` or, except for the transaction question, in `application/`. `ai/tools/check_boundaries.py` catches imports.
- `400` versus `422`: malformed request versus DTO validation failure.
- Off-by-one paging (1-based API, 0-based Spring Data).
- A DTO leaking into the application layer, or a JPA entity returned from a controller.
- `Money` as `double`.
- Generated or hand-written code that drifts from the OpenAPI file because nobody diffed them.
