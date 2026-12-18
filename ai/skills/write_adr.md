# Skill: Write an ADR

> Status: **Draft**  
> Visibility: **Public** (`/ai/skills/write_adr.md`)

Record an architectural decision the way ADR-0001 does, without deciding it on the owner's behalf.

## Use when
- A choice changes or extends ADR-0001 or architecture.md, picks a framework or library, shapes the public API contract or the security model, or has real alternatives with lasting consequences.
- A planned ADR is due: **ADR-0002** (JWT strategy) and **ADR-0003** (mapping strategy), reserved in [architecture.md](../../docs/architecture/architecture.md) §13.

Not for reversible implementation details. Record those under *Decisions* in a session log ([close_session](close_session.md)) and promote them later if they turn out to matter.

## Procedure
1. **Number and name.** Next free `NNNN` in `docs/architecture/adrs/`; file `adr_NNNN_slug.md`. Keep the reserved numbers for the planned ADRs.
2. **Start from** [templates/adr.md](../templates/adr.md), which mirrors the section order of [ADR-0001](../../docs/architecture/adrs/adr_0001_adopt_ddd_clean_architecture.md): Context, Decision, Alternatives Considered, Consequences, Implementation Notes, Acceptance Criteria, References.
3. **Set Status to `Proposed`.** Only the owner moves it to `Accepted`. Do not write "Accepted" yourself, even when the answer seems obvious.
4. **Alternatives must be real**: options someone could reasonably choose, with why not. ADR-0001 lists four. Name the decision you recommend and the trade-offs you accept.
5. **Make it checkable.** Acceptance Criteria should be things a reviewer can verify later.
6. **Update the places that list ADRs**, in the same change:
   - architecture.md §13: change "(planned)" to the real status and add the link.
   - `docs/index.md`: add it under *Decisions*.
   - If it supersedes an ADR, set the old one to `Superseded by ADR-NNNN`. Never rewrite an Accepted ADR's decision.
7. **Verify:** `ai/tools/verify.sh docs`, then an independent [reviewer](../agents/reviewer.md) pass if it touches security or the public contract.
8. **Hand it to the owner** with the open questions at the top of your message.

## Known inputs for the planned ADRs
Taken from the existing documents. Use them as a starting point, not as decisions.

**ADR-0002, JWT strategy**
- Stateless Spring Security + JWT, roles ADMIN/USER ([architecture.md](../../docs/architecture/architecture.md) §8).
- The plan's MVP lists signup/login, refresh tokens and roles; the architecture §13 title asks "refresh?". Needs a decision.
- ops.md names `JWT_SECRET` and `JWT_EXPIRATION_MINUTES`, which suggests a symmetric key. Check that against any signing-algorithm and rotation requirement ([ops.md](../../docs/ops.md) §6 asks for rotating secrets).
- Checklist §8: resource server or custom filter. Open.
- Never log tokens ([api_guidelines.md](../../docs/architecture/api_guidelines.md) §10).

**ADR-0003, mapping strategy**
- ADR-0001 §5 already says MapStruct by default and manual mapping when complex. The new ADR should settle where mappers live (web and persistence adapters), the mapping rules (dumb, no business logic) and how mappers are tested.

## Pitfalls
- Deciding in prose inside another document. If you notice a decision while writing, stop and write the ADR.
- An ADR that records the outcome but not the alternatives.
- Forgetting the index and architecture.md §13.
