# SimBA Manual (simba_manual)

Student manual and demo notebooks for the **SimBA** JupyterHub of GSOM SPbU / MiBA (https://simba-gsom.pu.ru, project `../simba-t1`). Bilingual RU/EN. This repo replaces the old public repo `vgarshin/gsom_jhub_manual` (a read-only copy lives in `../gsom_jhub_manual`, do not edit it).

## How the manual reaches users

- Each user-profile init container in `../simba-t1/helm/jupyterhub/simbaconfig.yaml` runs `git clone <repo> /tmp/manual`, then `rm -r /home/jovyan/__MANUAL/*; mv /tmp/manual/* /home/jovyan/__MANUAL`. So the whole repo (not dotfiles) lands in `~/__MANUAL` at **every server start**, and user edits there are lost.
- **Still points at the OLD repo.** Switching the clone URL to this repo is a pending task (user will do it later; draft the change on request). Plan: clone a release **tag** (`--depth 1 --branch vYYYY.N`), see `RELEASING.md`. A config change needs the GitLab `deploy` job.
- Notebooks may therefore refer to shipped files only by absolute path `/home/jovyan/__MANUAL/...`.

## Layout

| Path | What |
|---|---|
| `README.md` | Short bilingual entry point and contents table |
| `docs/` | `login.md`, `storage-and-quotas.md`, `ai-agent.md`, `troubleshooting.md`, `profiles.md` (**generated**, do not edit) |
| `notebooks/NN-topic/NN_name.ipynb` | Demos grouped by topic: `00-start`, `10-data-science`, `20-big-data`, `30-databases`, `40-orchestration`, `50-ai`, `60-languages`, `90-remote` |
| `notebooks/00_START_HERE.ipynb` | Index table notebook → required profile (**generated** by `tools/build_docs.py`) |
| `profiles.yaml` | Registry of profile names shown on the spawn page; keys used by `envcheck` |
| `manutils/` | `envcheck.py` (profile check used in every notebook), `stapp.py`, `start-mlflow.sh`, `mapreduce/` (notebook helpers) |
| `data/`, `images/` | Sample datasets, screenshots (many are stale, see below) |
| `snippets/` | JupyterLab code-snippet JSON files |
| `archive/` | Retired notebooks (gpt4all chat-bot), not maintained |
| `tools/` | `check.py` (static checks, runs in CI), `build_docs.py` (generators), `run_notebooks.sh` (papermill in a profile image) |
| `.github/workflows/check.yml` | CI: regenerate docs, fail on diff, run `check.py` |
| `CONTRIBUTING.md`, `RELEASING.md`, `CHANGELOG.md` | Rules, release/tag procedure, history |

## Notebook conventions (enforced by `tools/check.py`)

- File name `NN_snake_case.ipynb`, ASCII.
- Cell 0: markdown with tag `manual-header` (profile, prerequisites). Cell 1: code with tag `manual-envcheck` calling `envcheck.check('<key>')`. Keys: `any ds spark db1 db2 airflow hadoop r cpp ai`, add `+proxy` for apps served through jupyter-server-proxy. `check` only prints a verdict, never raises.
- Absolute `/home/jovyan/__MANUAL/data|manutils/...` for files; markdown images relative `../../images/...`.
- No hardcoded hosts/IPs (stale ones are flagged), no saved error outputs, no secrets.
- Profile names must equal `display_name` in `simba-t1/.../simbaconfig.yaml`. If the platform renames a profile: update `profiles.yaml`, `manutils/envcheck.py`, grep notebooks, rebuild docs.

## Platform facts the manual depends on (from simba-t1; re-verify when they change)

- Profiles (spawn page): Data Science environment (+ "with AI agent", the default), Minimal Python, Spark (S3), Databases #1 (PostgreSQL, SQLite), Databases #2 (MongoDB, ClickHouse), Airflow, Hadoop (YARN) and Spark, R, C++, plus GPU/"advanced" variants for chosen users.
- Home folder dirs: `__MANUAL` (overwritten), `__SHARED` (public RW), `__DATA` (RO), project folders `__<NAME>` for members (`DATA_PROJECTS_USERS` in `users.json`).
- Disk quota 20 GB standard / 40 GB large (`DISK_QUOTA_*` in `users.json`); spawn is blocked when used ≥ limit.
- Demo PostgreSQL: service `miba-postgres-demo:5432`, creds in env `POSTGRESQL_USER` / `POSTGRESQL_PASSWORD`. Singleuser env also has `JUPYTERHUB_HOST_NAME`.
- AI agent: OpenCode + Jupyter AI in the DS+AI and Spark images; per-user LiteLLM key, weekly budget (`budgets.json`: 500 RUB standard), `python3 ~/.config/opencode/budget`, default model DeepSeek V4 Pro. Keep `docs/ai-agent.md` and the 50-ai notebook consistent with `budgets.json` and `opencode.json`.
- Login page offers "Sign in with GSOM account" (Azure AD), "Keycloak SPBU" and "Yandex.Passport" (seen in the live screenshot `images/shots/hub_login.png`; re-check `simba-t1/CLAUDE.md`, which says Keycloak is hidden). The login page also has a "the manual" link: it must be repointed to this manual together with the Help page.

## JupyterHub Help page — REQUIRED link (implemented in simba-t1 working tree 2026-10-29, not committed/deployed)

The hub already has a **Help page** (`/hub/help`: FAQ accordion + news from `static/news.json`; template `simba-t1/ui/vtbdesign/templates/help.html`, handler `HelpPageHandler` in `simbaconfig.yaml`, linked as "Help" in the nav bar of `page.html`). The manual **must be connected to that page** (a "Manual" section/link there, and the entry in the user-facing menu), and then **kept in sync**:

- Done: `help.html` has a first FAQ item "Where do I start? The manual and demo notebooks" (structure, tips, links to `docs/*.md`) and `news.json` has a "New manual" entry. The repo URL is the single Jinja variable `manual_url` at the top of `help.html` (currently the assumed `https://github.com/vgarshin/simba_manual`, branch `master`: fix if the real repo differs; pin to a tag later). Also repoint the "the manual" link in `login.html` (line ~157) and the `git clone` lines in `simbaconfig.yaml`. Needs GitLab `restart-hub` (templates) and, for the clone URL, `deploy`.
- Hub-side content is NOT automatically derived from this repo. Whenever the manual changes in a way users see (profiles, quotas, folders, AI budget/models, login steps, troubleshooting, new/removed notebooks), **update the Help page too** (`help.html` FAQ and/or `news.json`) in `simba-t1`, in the same working session or note it explicitly as a follow-up. Overlap to keep consistent: hardware/profiles FAQ, disk quota FAQ, AI budget FAQ.
- Preferred approach to avoid drift: Help links to the rendered manual docs (GitHub pages/blob URLs of `docs/*.md` at the released tag) instead of duplicating text; keep only short FAQ answers on the Help page.
- Publishing UI changes: templates/static need the GitLab `restart-hub` job; config changes need `deploy` first (see `simba-t1/CLAUDE.md`). Tell the user which jobs to play. Update `simba-t1` README/TODO when behaviour changes.
- Checklist to run after any manual change: (1) `python3 tools/build_docs.py && python3 tools/check.py`, (2) CHANGELOG entry, (3) Help page/`news.json` updated or follow-up noted, (4) tag a release, (5) platform clone tag bumped if the manual is pinned.

## Screenshots (automated)

`tools/screenshots.py` + catalogue `tools/shots.yaml` (Playwright with system Chrome, venv `~/.venvs/simba-shots`) write `images/shots/<name>.png`: `login` (one-time manual sign-in, session saved), `list`, `shoot [names]`. Kinds: `public` (login page), `hub` (saved session), `lab` (the test user's server is started via hub API with the profile slug, then `/user/<u>/lab?token=`). Selectors marked DRAFT in `shots.yaml` are unverified.
- **Secrets are never in the repo or chat**: `~/.config/simba-manual/screenshots.env` (SIMBA_USER, SIMBA_TOKEN, mode 600) and `state.json` there; dedicated test account; short-lived token. Never print or ask the user to paste them. Details in `CONTRIBUTING.md`.
- The old `images/manual_*`, `remote_*` are stale (old login, spawn page, URL). After the new shots exist, repoint `docs/login.md` and notebooks to `images/shots/*` and delete the old ones. Re-run after UI changes in `simba-t1/ui/vtbdesign`.

## Known open items

- Screenshots stale until the first full run of `tools/screenshots.py` with the test account (only the public `hub_login` shot is testable without credentials). `snippets/s3_credentials.json` refers to `access_bucket.json` users no longer get; Spark notebook has no S3 example. `start-mlflow.sh` pins `mlflow==2.19.0`; check Dask/Streamlit/Dash versions.
- Nothing has been executed in live profiles yet (use a test server or `tools/run_notebooks.sh`).
- Repo not yet committed/pushed; hub still clones the old repo.

## Working style

- Reply in English unless the user writes in Russian. Docs/notebooks: English with RU alongside for student-facing instructions.
- Minimal changes, match surrounding style. Do not commit or push unless asked. Keep the old repo untouched.
- Update `CHANGELOG.md` and this file when structure or process changes.
