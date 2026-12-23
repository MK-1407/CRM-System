# Version Control and Development Workflow

## Branching model

- `main`: stable, demonstrable project state.
- `requirements/srs-baseline`: requirement baseline and requirement interpretation.
- `testing/traceability`: requirement-to-implementation mapping and expanded test plan.
- `docs/release-readiness`: documentation and release notes.

## Workflow

1. Create a branch from `main` for a coherent change.
2. Make the change and inspect it with `git diff`.
3. Run relevant tests.
4. Commit with an imperative, descriptive message.
5. Merge the branch into `main`.
6. Tag a release only after reviewing what is actually included.

## Useful commands

```bash
git status
git branch --all
git switch -c requirements/srs-baseline
git add docs/SRS_REQUIREMENTS.md
git commit -m "docs: baseline expanded CRM requirements"
git switch main
git merge --no-ff requirements/srs-baseline
git log --graph --oneline --decorate --all
git tag -a v1.1.0 -m "CRM requirements baseline and traceability"
```

## Integrity note

The current project has a small working prototype. A documented requirement is not automatically an implemented feature. Check `docs/REQUIREMENTS_TRACEABILITY.md` before claiming conformance. Commits in this reconstructed repository record the actual preparation work and should not be represented as commits made during earlier dates.
