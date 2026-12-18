# Prompt: CRM documentation set

> Status: **Reconstructed** (inferred from the resulting documents, not the original prompts)  
> Visibility: **Public** (`/docs/journal/prompts/2026-12-18_crm_docs_set_generation.md`)

## Purpose
A single prompt that should regenerate the initial documentation set under `/docs`
(plan, kickoff checklist, architecture, ADR-0001, OpenAPI stub, API guidelines, ops, index).

## Notes
- The originals were most likely a chain of short prompts, one per document, in a
  multi-thread workflow (ADR-0001 lists "Architecture & Docs Thread" as decision owner).
- The **Consistency rules** section is an addition. It fixes problems the original
  documents ended up with: `/api` vs `/api/v1`, the Java version, an invalid OpenAPI
  root, and references to files that were never created.

## Prompt

```text
You are a senior Java/Spring Boot architect and technical writer. Produce a
documentation set for a portfolio-grade CRM REST API. No code yet: docs only,
as Markdown files in a Git repo.

## Project context
- Product: CRM REST API (accounts/companies, contacts, deals, activities/tasks,
  notes, users). MVP focus: deals in the "sales" context.
- Stack: Java 27, Spring Boot, Gradle, PostgreSQL, Spring Data JPA (Hibernate),
  Flyway, MapStruct, Spring Security + JWT, springdoc-openapi, Testcontainers,
  JUnit 5/Mockito, Actuator + Micrometer, Resilience4j. Lombok optional; prefer
  records for DTOs/VOs.
- Architecture: DDD + Clean Architecture (ports & adapters) as a modular
  monolith. One deployable unit, one Gradle module, boundaries enforced by
  package. Root package com.example.crm with bounded contexts `sales`,
  `activities` and `shared` (shared kernel: cross-context VOs and utilities
  only, no business rules).
- Audience: me (a developer learning the stack) and future contributors.
  Write concisely, with bullets, tables and Mermaid diagrams. No filler.

## Deliverables (create in this order, under /docs)
1. springboot_crm_plan.md: goal, MVP scope, recommended stack, 10 milestones
   (bootstrap -> auth -> accounts/contacts -> deals -> activities -> cross-cutting
   -> docs/observability -> hardening -> packaging -> QA), estimation
   framework (story points / velocity), per-endpoint Definition of Done,
   accelerators, and a Spring Initializr curl bootstrap.
2. crm_kickoff_checklist.md: numbered, actionable checklist with 🔲 items
   (prereqs, repo init, docs scaffolding, Docker, profiles, Flyway, domain/
   application skeleton for sales, adapters, JWT, OpenAPI, testing pyramid,
   CI/CD with GitHub Actions, quality gates, first feature end-to-end,
   runbook, backlog seeds).
3. architecture/architecture.md: overview, goals/non-goals, architecture style,
   package blueprint (tree), shared-kernel rules, dependency rule, cross-cutting
   policies (Problem+JSON, validation, transactions, logging, observability,
   resilience), persistence, mapping, security, API/docs, testing strategy
   (~70% coverage), build/deploy, initial contexts, planned ADRs 0001-0003,
   Mermaid diagrams, glossary.
4. architecture/adrs/adr_0001_adopt_ddd_clean_architecture.md: Status, Context,
   Decision, Alternatives Considered (big monolith, layered, microservices,
   hexagonal), Consequences (positive/negative + mitigations), Implementation
   Notes, Acceptance Criteria, References.
5. architecture/openapi/deals.yaml: OpenAPI 3.1 stub for GET/POST deals with
   pagination, bearer JWT, Problem+JSON error responses, and Deal/Money/
   DealStage (NEW, QUALIFIED, PROPOSAL, WON, LOST) schemas.
6. architecture/api_guidelines.md: REST conventions: JSON/UTF-8/ISO-8601 UTC/
   UUID/camelCase, URL versioning, resource naming, HTTP methods and canonical
   status codes, RFC-7807 error schema + problem-type registry, offset and
   cursor pagination, filtering, ETag/If-Match, Idempotency-Key, security,
   observability (X-Request-Id), examples (201 create, 422 validation),
   compatibility contract, per-endpoint checklist.
7. ops.md: environments and profiles (dev/test/prod), configuration via env
   vars, CI/CD pipeline stages, deployment, observability (health, metrics,
   tracing, logging, dashboards), security ops, runbook (make targets),
   backups, incident response, future enhancements.
8. index.md: table of contents linking every document, with Architecture
   grouped into Architecture / API Guidelines / Decisions / Open API.
   Update it each time a document is added.

## Conventions for every document
- Header block: `> Status: **Draft**` and `> Visibility: **Public** (`<path>`)`.
  ADRs use Status / Date / Decision Owners / Visibility instead.
- Index Policy (state it at the end of the architecture doc): public docs live
  under /docs and are linked from docs/index.md; sensitive or exploratory
  notes live under /docs/private (git-ignored) and are linked from
  docs/private/index.md.
- Filenames: lowercase snake_case, no timestamps. ADRs are named
  adr_NNNN_<slug>.md.
- Mermaid for diagrams. Sections numbered in architecture, API and ops docs.
- Cross-references must use the final paths above and resolve.

## Consistency rules (resolve these now, not later)
- API base path is /api/v1 everywhere, including the OpenAPI stub, the
  checklist and the examples.
- One Java version across all documents.
- OpenAPI file must be valid 3.1 (metadata only under `info`).
- Do not reference files you are not creating, or list them as TODO
  explicitly (getting-started.md, docs/private/index.md, adrs/README.md).

## Process
Commit one document at a time with a short imperative message. After each
document, update docs/index.md. When finished, list any open decisions
(JWT strategy, mapping strategy) as the planned ADR-0002 and ADR-0003.
```
