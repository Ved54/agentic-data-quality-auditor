# 📦 Git Workflow & Branching Strategy

This document defines the Git workflow, branching model, and contribution guidelines for the **Agentic Data Quality Auditor** project.

---

## 🌳 Branching Strategy

We follow a simplified **Git Flow** model:

```
production        → Production-ready code (stable)
dev     → Integration branch (default)
vedant/*    → Feature branches (Data Engineering / DevOps)
aditi/*     → Feature branches (AI/ML / Agent)
docs/*      → Documentation branches
```

---

## 🔑 Branch Responsibilities

### `production`

* Always stable and production-ready
* Used for demos and final output
* No direct commits allowed

---

### `dev` (Default Branch)

* Active devment happens here via PRs
* All feature branches merge into `dev`
* Should reproduction stable and runnable

---

### Feature Branches

Each contributor works in their own namespace:

#### Vedant

```
vedant/spark-profiler
vedant/airflow-dag
vedant/docker-setup
```

#### Aditi

```
aditi/langgraph-setup
aditi/agent-tools
aditi/report-writer
```

---

## 📚 Documentation Branch (`docs/*`)

### 🎯 Purpose

The `docs/*` branches are used for:

* Adding or updating documentation files (e.g., README, guides)
* Writing architecture explanations
* Adding setup or onboarding instructions
* Improving clarity and structure of documentation

This ensures:

* Separation of code and documentation changes
* Cleaner commit history
* Easier review process

---

### 🌱 Creating a Docs Branch

Always branch from `dev`:

```bash
git checkout dev
git pull origin dev

git checkout -b docs/<topic-name>
```

Example:

```bash
git checkout -b docs/git-setup
```

---

### 💾 Committing Documentation Changes

```bash
git add docs/GIT_SETUP_GUIDE.md
git commit -m "docs: add git setup guide"
```

---

### 📤 Pushing Docs Branch

```bash
git push -u origin docs/<topic-name>
```

---

### 🔀 Pull Request for Docs

* Base branch: `dev`
* Compare: `docs/<topic-name>`

---

### 🧹 Cleanup After Merge

```bash
git checkout dev
git pull origin dev

git branch -d docs/<topic-name>
git push origin --delete docs/<topic-name>
```

---

## 🚀 Initial Setup (For New Contributors)

```bash
# Clone the repository
git clone <repo-url>
cd agentic-data-quality-auditor

# Checkout dev branch
git checkout dev
git pull origin dev
```

---

## 🌱 Creating a New Feature Branch

Always branch from `dev`:

```bash
git checkout dev
git pull origin dev

git checkout -b vedant/feature-name
```

Example:

```bash
git checkout -b vedant/spark-profiler
```

---

## 💾 Making Changes & Committing

Use **conventional commits**:

```bash
git add .
git commit -m "feat(profiling): add null percentage computation"
```

### Commit Types:

* `feat` → new feature
* `fix` → bug fix
* `test` → tests
* `docs` → documentation
* `chore` → config/build
* `refactor` → code improvement

---

## 📤 Pushing Your Branch

```bash
git push -u origin vedant/feature-name
```

---

## 🔀 Creating a Pull Request (PR)

1. Go to GitHub
2. Click **"Compare & pull request"**
3. Set:

   * Base: `dev`
   * Compare: your branch
4. Add description
5. Request review

---

## ✅ PR Rules

* No direct commits to `dev` or `production`
* At least **1 review required**
* CI must pass (once enabled)
* Code should be tested

---

## 🔁 Merging Workflow

```
Feature Branch → dev → production
```

### Flow:

1. Feature branch → PR → `dev`
2. After stability → PR → `production`

---

## 🔄 Keeping Your Branch Updated

```bash
git checkout dev
git pull origin dev

git checkout vedant/feature-name
git merge dev
```

---

## ⚠️ Important Guidelines

* Never commit `.env` files
* Always pull latest `dev`
* Keep branches small and focused
* Delete branches after merging

---

## 🧹 Deleting a Branch

```bash
git branch -d <branch-name>
git push origin --delete <branch-name>
```

---

## 🧠 Best Practices

* Write meaningful commit messages
* Open PRs early
* Review each other's code
* Keep `production` clean and demo-ready

---

## 🎯 Summary

* `production` → production
* `dev` → integration (default)
* `vedant/*`, `aditi/*`, `docs/*` → scoped work
* PR-based workflow only

---

This workflow ensures:

* Clean collaboration
* Clear ownership boundaries
* Production-ready codebase

---
