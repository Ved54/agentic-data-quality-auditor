# Project Status — Agentic Data Quality Auditor

Track what is done, in progress, and reproductioning. Update this file as work is completed.

**Status key:** ✅ Done | 🔄 In Progress | ⬜ Not Started

---

## Infrastructure & Setup

| Task | Owner | Status |
|------|-------|--------|
| GitHub repo created | Vedant | ✅ |
| Directory structure scaffolded | Vedant | ✅ |
| `.gitignore` configured | Vedant | ✅ |
| `.env.example` committed | Vedant | ⬜ |
| `shared/config.py` implemented | Vedant | ⬜ |
| `shared/db.py` implemented | Vedant | ⬜ |
| Branch protection rules (production + dev) | Vedant | ✅ |
| Git workflow documented (`CLAUDE.md`, `GIT_SETUP_GUIDE.md`) | Vedant | ✅ |
| Collaborator added to repo | Vedant | ✅ |

---

## Docker Setup

| Task | Owner | Status |
|------|-------|--------|
| `docker/airflow/Dockerfile` written | Vedant | ⬜ |
| `docker/spark/Dockerfile` written | Vedant | ⬜ |
| `docker-compose.yml` implemented | Vedant | ⬜ |
| `docker-compose.dev.yml` implemented | Vedant | ⬜ |
| `Makefile` implemented (build/up/down/logs/test/shell targets) | Vedant | ⬜ |
| Full stack boots with `make up` | Vedant | ⬜ |

---

## Phase 1 — MVP (Weeks 1–2)

### Vedant — Pipeline

| Task | File | Status |
|------|------|--------|
| CSV ingestor | `pipeline/ingestion/csv_ingestor.py` | ⬜ |
| Spark profiler (null_pct, distinct, min/max/mean/stddev, dtype) | `pipeline/profiling/spark_profiler.py` | ⬜ |
| SQLAlchemy `profile_stats` table schema | `pipeline/storage/models.py` | ⬜ |
| DB writer (writes one row per column per run) | `pipeline/storage/writer.py` | ⬜ |
| Airflow DAG (4 tasks: ingest → profile → store → trigger_agent) | `pipeline/dags/audit_dag.py` | ⬜ |
| Mock dataset (`data/mock/orders.csv`) | `data/mock/` | ⬜ |
| `pipeline/requirements.txt` populated | Vedant | ⬜ |

### Aditi — Agent

| Task | File | Status |
|------|------|--------|
| `query_profile_stats()` tool | `agent/tools/query_profile.py` | ⬜ |
| `classify_issues()` tool | `agent/tools/classify_issues.py` | ⬜ |
| `propose_fix()` tool | `agent/tools/propose_fix.py` | ⬜ |
| LangGraph state machine (planner → tool_executor → report_writer) | `agent/graph/audit_graph.py` | ⬜ |
| Report writer prompt | `agent/prompts/report_writer.txt` | ⬜ |
| `agent/requirements.txt` populated | Aditi | ⬜ |

### Integration

| Task | Status |
|------|--------|
| Integration contract agreed (profile_stats schema locked) | ⬜ |
| Full pipeline runs end-to-end: ingest → profile → store → agent → report | ⬜ |
| Sample audit report saved to `data/reports/` | ⬜ |

---

## Phase 2 — Multi-source + Baseline (Weeks 3–4)

### Vedant

| Task | File | Status |
|------|------|--------|
| Postgres ingestor | `pipeline/ingestion/db_ingestor.py` | ⬜ |
| API mock ingestor | `pipeline/ingestion/api_ingestor.py` | ⬜ |
| Baseline store + diff logic | `pipeline/storage/baseline.py` | ⬜ |
| Schema drift detection (extend spark_profiler) | `pipeline/profiling/spark_profiler.py` | ⬜ |

### Aditi

| Task | File | Status |
|------|------|--------|
| Baseline diff tool | `agent/tools/baseline_diff.py` | ⬜ |
| Severity tuning (extend classify_issues) | `agent/tools/classify_issues.py` | ⬜ |
| Multi-dataset report prompt | `agent/prompts/` | ⬜ |

---

## Phase 3 — CI/CD & Testing (Weeks 5–6)

| Task | Owner | Status |
|------|-------|--------|
| `ci-pipeline.yml` — lint + tests on pipeline/** pushes | Vedant | ⬜ |
| `ci-agent.yml` — lint + tests on agent/** pushes | Aditi | ⬜ |
| Pipeline unit tests (happy path + edge cases) | Vedant | ⬜ |
| Agent unit tests | Aditi | ⬜ |
| `make test-pipeline` passes locally | Vedant | ⬜ |
| `make test-agent` passes locally | Aditi | ⬜ |
| All tests passing in GitHub Actions | Both | ⬜ |

---

## Phase 4 — Full Product (Weeks 7–8)

| Task | Owner | Status |
|------|-------|--------|
| Streamlit dashboard | `agent/dashboard/app.py` | Aditi | ⬜ |
| README with architecture diagram | Both | ⬜ |
| `docker-compose.prod.yml` | Vedant | ⬜ |
| GitHub Actions deploy workflow | Vedant | ⬜ |
| Kubernetes manifests (stretch goal) | `k8s/` | Vedant | ⬜ |
| End-to-end demo video | Both | ⬜ |

---

## Final Launch Checklist

### Repo & Docs
- [ ] README complete with architecture diagram, setup steps, ownership table
- [ ] All Python modules have docstrings
- [ ] `.env.example` is up to date
- [ ] No secrets in any committed file
- [ ] All branches merged into dev; dev merged into production

### Vedant's Sign-off
- [ ] CSV, Postgres, API ingestors working
- [ ] Spark profiler writing all required fields
- [ ] `profile_stats` seeded with 3+ datasets and 10+ runs
- [ ] Airflow DAG visible in UI, runnable, retries on failure
- [ ] `docker compose up` brings full stack up in under 2 minutes
- [ ] All pipeline tests pass in GitHub Actions

### Aditi's Sign-off
- [ ] All three agent tools return correct output
- [ ] LangGraph graph runs end-to-end from run_id to Markdown file
- [ ] Report contains: summary, per-issue severity, stats, SQL fix proposals
- [ ] All agent tests pass in GitHub Actions

### Integration Sign-off
- [ ] Full pipeline runs without manual intervention
- [ ] Sample audit report committed to `data/reports/sample/`
- [ ] Both contributors can run `make up` from a fresh clone in under 5 minutes
