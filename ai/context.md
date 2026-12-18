# Project Context

> Status: **Draft**  
> Visibility: **Public** (`/ai/context.md`)

What an assistant needs to know before touching this repository. This file **points** to the documentation instead of restating it. When a rule here and the source disagree, the source wins and this file should be fixed.

## 1. What this is
A portfolio-grade **CRM REST API**: Java 27, Spring Boot, Gradle, PostgreSQL, built as a **DDD + Clean Architecture modular monolith** (one deployable, one Gradle module, boundaries enforced by package). Contexts: `sales` (MVP focus: deals), `activities`, `shared` (shared kernel). Audience for the docs: the owner (learning the stack) and future contributors.

## 2. Current state: check, don't trust
At the time of writing the repository is **documentation only**: no build files, no `src/`, no CI, no `Makefile`. Confirm with `git ls-files` before relying on this. If code exists, trust the code over this section and over the plans in `docs/`.

## 3. Document map and precedence
When documents disagree, resolve in this order and **report the conflict** instead of silently picking one.

| Order | Document | Authority |
|---|---|---|
| 1 | [ADR-0001](../docs/architecture/adrs/adr_0001_adopt_ddd_clean_architecture.md) (Accepted) | Architectural decisions; changing one needs a new ADR |
| 2 | [architecture.md](../docs/architecture/architecture.md) | Package blueprint, dependency rule, cross-cutting policies |
| 3 | [api_guidelines.md](../docs/architecture/api_guidelines.md), [deals.yaml](../docs/architecture/openapi/deals.yaml) | REST conventions; the OpenAPI file is a deliberately minimal stub |
| 4 | [ops.md](../docs/ops.md) | Environments, config, CI/CD, observability |
| 5 | [springboot_crm_plan.md](../docs/springboot_crm_plan.md), [crm_kickoff_checklist.md](../docs/crm_kickoff_checklist.md) | Plans: scope, milestones, Definition of Done, task queue (✅/🔲) |
| 6 | [journal/](../docs/journal/logs/README.md) | History: session logs and prompts. Never authoritative |

Entry point for all of it: [docs/index.md](../docs/index.md).

## 4. Rules that bite most
Details live in the linked documents. These are the ones assistants break first.

**Architecture** ([architecture.md](../docs/architecture/architecture.md) §3–4)
- `domain` imports nothing outside the language. `application` depends only on `domain` and ports. Spring, JPA and web types live in `adapters/` and `config/`.
- Package root `com.example.crm`; one folder per context with `domain/`, `application/`, `adapters/{web,persistence}/`, `config/`.
- `shared/` holds cross-context value objects and utilities only, with no business rules. Changing it needs review from every context that uses it.
- Check mechanically with [tools/check_boundaries.py](tools/check_boundaries.py).

**API** ([api_guidelines.md](../docs/architecture/api_guidelines.md))
- Base path `/api/v1`. JSON `camelCase`, UTC ISO-8601 timestamps, UUID public ids.
- Errors are RFC-7807 `application/problem+json`. `422` for DTO validation, `400` for malformed requests, `409` for conflicts.
- `201` carries a `Location` header. Pagination is `page` (**1-based**), `size`, `sort=field,dir` with the `content` + `page` envelope. Spring Data pages are 0-based, so convert in the web adapter.
- Per-endpoint checklist: api_guidelines §14. Definition of Done: [plan](../docs/springboot_crm_plan.md) "Definition of Done".

**Data and config** ([ops.md](../docs/ops.md), [checklist](../docs/crm_kickoff_checklist.md) §4–5)
- Schema changes go through Flyway only (`ddl-auto` disabled). Add a new versioned migration; never edit one that has been applied. Seed data is dev-only.
- Configuration comes from environment variables. No secrets in the repository, logs or docs.

**Testing** ([architecture.md](../docs/architecture/architecture.md) §10)
- Unit tests for domain and application. Slice tests: `@WebMvcTest`, `@DataJpaTest`, `@JsonTest`. E2E: `@SpringBootTest` with a Postgres Testcontainer (needs Docker). Target about 70% coverage, concentrated on domain rules and core flows.

## 5. Documentation conventions
Derived from the existing docs and the [prompt that generated them](../docs/journal/prompts/2026-12-18_crm_docs_set_generation.md).
- File names are lowercase `snake_case`, with **no timestamps**. Exceptions: `README.md`, and the journal: session logs and prompt records are named `YYYY-MM-DD_slug.md` (the date is the writing date). ADRs are `adr_NNNN_slug.md`.
- Header block under the title: `> Status: **Draft**` and `> Visibility: **Public** (`<path>`)`. ADRs use Status / Date / Decision Owners / Visibility.
- Numbered sections in architecture, API and ops docs. Diagrams in Mermaid. Concise, bullets and tables, no filler.
- **Index Policy:** public docs live under `docs/` and are linked from `docs/index.md`. Sensitive or exploratory notes live in `docs/private/` (git-ignored), linked only from `docs/private/index.md`.
- Cross-references must resolve. Do not link to a file that does not exist; mark it "(planned)" the way existing docs do.
- Consistency rules from the prompt journal: one Java version everywhere, `/api/v1` everywhere, valid OpenAPI 3.1 (metadata only under `info`).
- Finishing a kickoff-checklist item means flipping 🔲 to ✅ in the same change.
- Commits: one document at a time, short imperative subject, sentence case (`Add API Guidelines document`, `Fix documentation inconsistencies`). The checklist prescribes `chore: init spring boot project` for the init commit.

## 6. Open questions: raise them, don't settle them silently
Delete an item here when it is resolved (for example, when an ADR is accepted).

1. **Where does the code live?** Checklist §1 says "create repo `crm-api`", the plan's bootstrap unzips into `crm-api/`, yet CI is meant to write into this repo's `docs/architecture/openapi/`. Same repo or not is undecided. Tools in `ai/tools/` find sources wherever they are.
2. **`@Transactional` placement.** architecture.md §5 puts transaction boundaries on application services; §4 says Spring lives only in adapters/config. Needs a decision (candidate ADR). `check_boundaries.py` reports it as a warning.
3. **ADR-0002 (JWT strategy)** and **ADR-0003 (mapping strategy)** are planned, not written. The plan promises refresh tokens, the ADR title says "refresh?", and checklist §8 leaves "resource server or custom filter" open. Do not pick silently. Draft an ADR as `Proposed`.
4. **Advance-stage endpoint.** Checklist §13 needs "advance deal stage", but the OpenAPI stub only has list and create, and api_guidelines §3 only hints at `:action` style paths.
5. **Money precision.** The stub types `Money.amount` as `number`/`double`, while a domain `Money` value object should be exact (decimal). Decide before generating code from the contract.
6. **Planned but missing files:** `getting-started.md`, `docs/private/index.md`, `adrs/README.md`, `make` targets (ops.md §7). Do not link to them as if they exist.
