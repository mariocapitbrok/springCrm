# Tools

> Status: **Draft**  
> Visibility: **Public** (`/ai/tools/README.md`)

Small, dependency-free scripts that give an assistant (or a human) evidence instead of a feeling. They need `python3` (3.8+) and `bash`. Nothing here depends on a particular LLM or platform.

## Run
```bash
ai/tools/verify.sh              # everything that applies to the repo as it is now
ai/tools/verify.sh docs         # documentation checks only
ai/tools/verify.sh code         # boundary check + ./gradlew check (skipped until a wrapper exists)
ai/tools/verify.sh docs --strict   # warnings fail too
```
Exit code `0` means no errors, `1` means at least one error (or a warning under `--strict`). Output lines are `ERROR|WARN <path>:<line>: <message>`.

## check_docs.py
Scans `docs/` (except `docs/private/`) and `ai/`.

| Check | Level | Catches |
|---|---|---|
| Links | ERROR | Relative Markdown links that do not resolve (code blocks and `ai/templates/` are ignored) |
| Index reachability | ERROR | A file under `docs/` that cannot be reached by following links from `docs/index.md` |
| File and folder names | ERROR | Not lowercase `snake_case`, or a timestamp in the name. Exception: files in `docs/journal/logs/` and `docs/journal/prompts/` **must** be `YYYY-MM-DD_slug.md` with a real date |
| `ai/` registry | ERROR | A file under `ai/` not linked from `ai/README.md` |
| Capability profiles | ERROR | An agent without a `Capability profile:` line, or naming a profile missing from `ai/models.md` |
| OpenAPI | ERROR | Not 3.1; invalid root keys; unresolved `$ref`; duplicate `operationId`; 4xx/5xx without `application/problem+json`. Needs PyYAML, otherwise skipped with a warning |
| Header block | WARN | Missing `Status:` / `Visibility:` in the first lines |
| Consistency | WARN | More than one Java version; an API path without `/api/v{n}` |
| Model names | WARN | A model or vendor model name anywhere in `ai/` except `ai/models.md` |

## check_boundaries.py
Reads `import` lines in any `src/main/java/com/example/crm` tree, wherever it is, and enforces the dependency rule from ADR-0001 and architecture.md §3–4. With no Java sources it says so and exits `0`.

| Rule | Level |
|---|---|
| `domain` imports only `java.*`, its own domain and `shared` | ERROR |
| `application` imports no Spring, JPA/Hibernate, servlet, Jackson, MapStruct, Bean Validation or springdoc types, and not its own `adapters`/`config` | ERROR |
| A context imports another context (only `shared` is allowed) | ERROR |
| `shared` imports any context | ERROR |
| `@Transactional` in `application` (architecture.md §5 and §4 disagree) | WARN |
| Lombok in `domain` or `application` (ADR-0001: optional) | WARN |

It checks imports, which is the common failure and cheap to detect. It does not replace ArchUnit tests (ADR-0001 mentions adding them later) or a reviewer.

## verify.sh
Runs the checks that apply: documentation always; boundaries and `./gradlew check` when code exists. Gradle `check` includes tests, so E2E needs Docker (Testcontainers). Once `make` targets exist ([ops.md](../../docs/ops.md) §7), prefer them and update this script.

## Adding a check
1. Add a function to the right script that appends to the report, with a level: ERROR only when a failure is unambiguous and cheap to fix, WARN for convention drift.
2. Keep it standard-library only. If a check needs something else, make it optional and skip with a warning, as OpenAPI does without PyYAML.
3. Add a row to the table above, and make sure a deliberately broken input triggers it.
4. Run `ai/tools/verify.sh docs`.

A check that cries wolf trains everyone to ignore the output. When a rule has legitimate exceptions, fix the rule, not the reader.
