# PLAYBOOK — patty

Procedural reference. Changes here never trigger a version bump. This file consolidates
the "how" behind `CLAUDE.md`. It is a living document — refine as conventions settle.

---

## Git conventions

- **git CLI only** — never the GitHub API or other abstractions.
- **Branch strategy:** _(to confirm)_ trunk-based on `main`; short-lived `feat/*`,
  `fix/*`, `docs/*` branches for anything non-trivial.
- **Never force push.** **Never push without explicit confirmation** — ask every time.
- **Conventional Commits:** `feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `chore:`,
  `test:`, `build:`, `ci:`. Imperative mood, concise subject.

## Versioning (SemVer)

- Propose the bump level (major / minor / patch) **before** any commit or push; wait for confirmation.
- Pre-1.0.0: breaking changes may land as minor bumps; call them out explicitly.
- Every user-facing change is logged in `CHANGELOG.md` under the target release (Keep a Changelog style).

## Definition of Done (checklist)

1. `main` stable — all tests pass, build/lint clean.
2. `README.md` current.
3. `CHANGELOG.md` updated under the correct release.
4. `specs/SESSION.md` updated.

## Audit rotation

Proposed every ~5 meaningful exchanges (never run unilaterally). One dimension per cycle, in order:

1. Architecture
2. Test Coverage
3. Security
4. Performance
5. Agile & Scope
6. UX

→ then back to Architecture.

**Output format:** 3–6 bullets max — finding → why it matters → smallest next action.
File anything out of scope into `specs/BACKLOG.md` rather than fixing inline.

## File templates

### ADR (in `specs/DECISIONS.md`)
```
## ADR-NNNN — <title>
**Status:** PROPOSED | ACCEPTED | SUPERSEDED | OPEN
**Context:** why this decision is needed
**Decision:** what we chose
**Consequences:** trade-offs, follow-ups
```

### SESSION entry
```
## YYYY-MM-DD — <headline>
- what changed / what value it created
- decisions made (link ADRs)
- next step
```

### CHANGELOG entry (Keep a Changelog)
```
## [x.y.z] - YYYY-MM-DD
### Added / Changed / Fixed / Removed
- user-facing change
```
