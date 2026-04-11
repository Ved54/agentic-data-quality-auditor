# Claude Code Instructions

## Project Overview

**Agentic Data Quality Auditor** — Airflow + Spark pipeline that profiles datasets and stores stats in Postgres. A LangGraph agent reads those stats, classifies issues, proposes SQL fixes, and writes a Markdown audit report.

- **Vedant** owns: `pipeline/`, `docker/`, `shared/`, CI for pipeline, Docker/Airflow/Spark setup
- **Aditi** owns: `agent/`, CI for agent, Streamlit dashboard (Phase 4)
- **Shared contract:** `profile_stats` Postgres table — Spark writes it, agent reads it. Never change the schema without both agreeing.

**Current phase:** Phase 1 — MVP (all code files scaffolded but not yet implemented)

See `docs/PROJECT_STATUS.md` for the full progress checklist. Update it as tasks are completed.

---

## Git Workflow

### Branch Structure

```
main        → production (stable, demo-ready)
develop     → integration (default working branch)
vedant/*    → Vedant's feature branches (Data Engineering / DevOps)
aditi/*     → Aditi's feature branches (AI/ML / Agent)
docs/*      → documentation-only changes
```

### Rules — Always Follow

- Never commit directly to `main` or `develop`
- Never use `git add .` — always stage specific files by name
- Never commit `.env` files or secrets
- Always branch from `develop`, not `main`
- Delete feature branches after they are merged
- Keep branches small and focused on one thing

### Branch Protection

- `main` — requires PR + 1 approval; only Vedant (Ved54) can merge into main
- `develop` — requires PR + 1 approval from Vedant or a collaborator

### Creating a Feature Branch

```bash
git checkout develop
git pull origin develop
git checkout -b <name>/<feature>
```

Examples: `vedant/spark-profiler`, `aditi/langgraph-setup`, `docs/api-reference`

### Commit Messages — Conventional Commits

Format: `<type>(<scope>): <short description>`

```bash
git commit -m "feat(profiling): add null percentage computation"
```

Types:
- `feat` — new feature
- `fix` — bug fix
- `docs` — documentation only
- `test` — adding or updating tests
- `refactor` — code improvement, no behavior change
- `chore` — config, build, dependencies

### Pushing a Branch

```bash
git push -u origin <name>/<feature>
```

### Keeping a Feature Branch Up to Date

Use rebase (not merge) to keep history clean:

```bash
git checkout develop
git pull origin develop
git checkout <name>/<feature>
git rebase develop
```

If there are conflicts, resolve them, then `git rebase --continue`.

### Pull Request Flow

```
<name>/<feature>  →  PR to develop  (requires 1 approval)
                            ↓
                       develop  →  PR to main  (Vedant merges)
```

When creating a PR:
- Base branch: `develop` (for feature branches)
- Base branch: `main` (only when releasing from develop)
- Add a clear description of what changed and why

### Cleanup After Merge

```bash
git checkout develop
git pull origin develop
git branch -d <name>/<feature>
git push origin --delete <name>/<feature>
```

### Syncing main and develop

After merging develop into main, sync develop back:

```bash
git checkout develop
git pull origin develop
git merge main
git push origin develop
```

This prevents the "X commits behind" warning on GitHub.
