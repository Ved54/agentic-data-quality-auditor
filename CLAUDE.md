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
production         → live code (only Vedant resets this)
production_backup  → snapshot of production before each release (rollback target)
dev                → active development and testing (default working branch)
vedant/*           → Vedant's feature branches (Data Engineering / DevOps)
aditi/*            → Aditi's feature branches (AI/ML / Agent)
docs/*             → documentation-only changes
```

### Rules — Always Follow

- Never commit directly to `dev`, `production`, or `production_backup`
- Never use `git add .` — always stage specific files by name
- Never commit `.env` files or secrets
- Always branch from `dev`
- Delete feature branches after they are merged
- Keep branches small and focused on one thing

### Branch Protection

- `production` — only Vedant (Ved54) can reset this; no direct commits
- `production_backup` — only Vedant can reset this; no direct commits
- `dev` — requires PR + 1 approval from Vedant or a collaborator

### Creating a Feature Branch

```bash
git checkout dev
git pull origin dev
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
git checkout dev
git pull origin dev
git checkout <name>/<feature>
git rebase dev
```

If there are conflicts, resolve them, then `git rebase --continue`.

### Pull Request Flow

```
<name>/<feature>  →  PR to dev  (requires 1 approval)
```

When creating a PR:
- Base branch is always `dev`
- Add a clear description of what changed and why

### Cleanup After Merge

```bash
git checkout dev
git pull origin dev
git branch -d <name>/<feature>
git push origin --delete <name>/<feature>
```

### Releasing to Production

Only Vedant runs this. Steps in order:

**Step 1 — Backup current production:**
```bash
git checkout production_backup
git reset --hard origin/production
git push origin production_backup
```

**Step 2 — Release dev to production:**
```bash
git checkout production
git reset --hard origin/dev
git push origin production
```

### Rolling Back

If something breaks in production, restore from backup:

```bash
git checkout production
git reset --hard origin/production_backup
git push origin production
```
