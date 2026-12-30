# SimBA Manual (simba_manual)

Student manual and demo notebooks for the **SimBA** JupyterHub of GSOM SPbU / MiBA (https://simba-gsom.pu.ru, project `../simba-t1`). Bilingual RU/EN. This repo replaces the old public repo `vgarshin/gsom_jhub_manual` (a read-only copy lives in `../gsom_jhub_manual`, do not edit it).

## How the manual reaches users

- Since 2026-12-01 `__MANUAL` is a **read-only mount** of the dedicated bucket `simba-t1-manual-az1` in every user pod; the only writer is the `manual-sync` CronJob (`../simba-t1/manualsync/manual-sync.yaml`, daily, sha-gated) cloning this repo (dotfiles excluded). It replaced the per-boot postStart git clone that raced the singleuser startup and killed spawns on 2026-12-01.
- Releases are tags (`vYYYY.N`, see `RELEASING.md`); the CronJob tracks the default branch while `MANUAL_REF` is empty. To ship a release: set `MANUAL_REF` to the tag in `manualsync/manual-sync.yaml`, then run the GitLab `deploy` job.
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
| `data/`, `images/` | Sample datasets, screenshots: `images/<topic>/` mirrors `notebooks/<topic>/`; `images/shots/` is the automated pipeline output (see below) |
| `tools/` | `check.py` (static checks, runs in CI), `build_docs.py` (generators), `run_notebooks.sh` (papermill in a profile image) |
| `.github/workflows/check.yml` | CI: regenerate docs, fail on diff, run `check.py` |
| `CONTRIBUTING.md`, `RELEASING.md`, `CHANGELOG.md` | Rules, release/tag procedure, history |

## Notebook conventions (enforced by `tools/check.py`)

- File name `NN_snake_case.ipynb`, ASCII.
- Cell 0: markdown with tag `manual-header` (profile, prerequisites). Cell 1: code with tag `manual-envcheck` calling `envcheck.check('<key>')`. Keys: `any ds spark db1 db2 airflow hadoop r cpp ai`, add `+proxy` for apps served through jupyter-server-proxy. `check` only prints a verdict, never raises.
- Absolute `/home/jovyan/__MANUAL/data|manutils/...` for files; markdown images relative `../../images/<topic>/...` (the `images/` subfolder mirrors the notebook topic; automated shots live in `images/shots/`).
- No hardcoded hosts/IPs (stale ones are flagged), no saved error outputs, no secrets.
- Profile names must equal `display_name` in `simba-t1/.../simbaconfig.yaml`. If the platform renames a profile: update `profiles.yaml`, `manutils/envcheck.py`, grep notebooks, rebuild docs.

## Platform facts the manual depends on (from simba-t1; re-verify when they change)

- Profiles (spawn page, re-verified 2026-12-23): **Data Science environment with AI agent** (the default, image `simbadsaillmag`; the plain `simbadsai` profile was merged into it), Minimal Python, **Spark environment with AI agent** (`simbapysparks3`), Databases #1 (PostgreSQL, SQLite), Databases #2 (MongoDB, ClickHouse), Airflow, Hadoop (YARN) and Spark, R, C++, and — open to every user since 2026-12-23 — **Data Science environment with DeepSeek Harness** (`simbadsaillmdsh`, the DeepSeek agent harness: Web UI via jupyter-server-proxy + `@DeepSeek Harness` ACP persona in Jupyter AI; no OpenCode in that image; 3/4 CPU, 9G/12G RAM; notebook `50-ai/02`, envcheck key `dsh`). Still group-restricted dynamic profiles (advanced DS/Spark/ULTRA, GPU, Hermes Agent) — the manual mentions them only as a note in `docs/profiles.md`.
- Home folder dirs: `__MANUAL` (read-only mount, refreshed daily), `__SHARED` (public RW), `__DATA` (RO), project folders `__<NAME>` for members (`DATA_PROJECTS_USERS` in `users.json`).
- Home disk capacity is instance-specific. Refer readers to **Hub → Home** for capacity and sampled usage, and to `df -h /home/jovyan` for current free space in a running server.
- Demo PostgreSQL: service `miba-postgres-demo:5432`, creds in env `POSTGRESQL_USER` / `POSTGRESQL_PASSWORD`. Singleuser env also has `JUPYTERHUB_HOST_NAME`.
- AI agent: OpenCode + Jupyter AI in the DS+AI and Spark+AI images (both open to every user); per-user LiteLLM key, weekly budget (`budgets.json`: 500 RUB standard, `7d`). Model menu (2026-11-25): DeepSeek V4.1 Flash (Cloud.ru) (default), GLM-5.3-Flash, Qwen3.6 35B, Alice AI LLM Flash (small model). The free `opencode/glm-5.3-flash-free` tier was a limited-time OpenCode promotion and ended by 2026-12-24 — no free model is promised anywhere. `python3 ~/.config/opencode/budget` (or `/budget` in OpenCode) shows the exact per-key renewal time — do not promise a fixed Monday reset. Keep `docs/ai-agent.md` and the 50-ai notebook consistent with `budgets.json` and `opencode.json`.
- Login page (since 2026-11-06): "Sign in with Keycloak SPBU" (primary) and "Sign in with Yandex.Passport" (linked accounts); the Azure AD "Sign in with GSOM account" button was removed. Support contact in the manual and Help FAQ: support@gsom.spbu.ru (decision 2026-12-01; the login page temporarily shows otrs@spbu.ru queue 27). The login page "the manual" link points to this repo (fixed 2026-12-01).

## JupyterHub Help page — REQUIRED link (live since 2026-10-29)

The hub has a **Help page** (`/hub/help`: FAQ accordion + news from `static/news.json`; template `simba-t1/ui/vtbdesign/templates/help.html`, handler `HelpPageHandler` in `simbaconfig.yaml`, linked as "Help" in the nav bar of `page.html`). The manual is connected to that page and must be **kept in sync**:

- Done: `help.html` has a first FAQ item "Where do I start? The manual and demo notebooks" (structure, tips, links to `docs/*.md` at the released tag via the `manual_url`/`manual_ref` Jinja variables at the top of `help.html`) and `news.json` has manual entries. The `login.html` "the manual" link points to this repo. Template/static changes need the GitLab `restart-hub` job.
- Hub-side content is NOT automatically derived from this repo. Whenever the manual changes in a way users see (profiles, quotas, folders, AI budget/models, login steps, troubleshooting, new/removed notebooks), **update the Help page too** (`help.html` FAQ and/or `news.json`) in `simba-t1`, in the same working session or note it explicitly as a follow-up. Overlap to keep consistent: hardware/profiles FAQ, disk quota FAQ, AI budget FAQ.
- Preferred approach to avoid drift: Help links to the rendered manual docs (GitHub pages/blob URLs of `docs/*.md` at the released tag) instead of duplicating text; keep only short FAQ answers on the Help page.
- Publishing UI changes: templates/static need the GitLab `restart-hub` job; config changes need `deploy` first (see `simba-t1/AGENTS.md`). Tell the user which jobs to play. Update `simba-t1` README/TODO when behaviour changes.
- Checklist to run after any manual change: (1) `python3 tools/build_docs.py && python3 tools/check.py`, (2) CHANGELOG entry, (3) Help page/`news.json` updated or follow-up noted, (4) tag a release, (5) platform `MANUAL_REF` bumped to the new tag (`manualsync/manual-sync.yaml` + `deploy`).

## Screenshots (automated)

`tools/screenshots.py` + catalogue `tools/shots.yaml` (Playwright with system Chrome, venv `~/.venvs/simba-shots`) write `images/shots/<name>.png`: `login` (one-time manual sign-in, session saved), `list`, `shoot [names]`. Kinds: `public` (login page), `hub` (saved browser session; the hub HTML pages do NOT accept the API token), `lab` (the test user's server is started via hub API with the profile slug, then `/user/<u>/lab` with the `Authorization: token` header — `?token=` is rejected by this stack with a 302 to OAuth). Lab shots use a fresh named workspace (`/lab/workspaces/manual`) for a clean launcher, hide the user avatar (`.jp-MenuBar-anonymousIcon`) and collapse all home rows except `__DATA`/`__MANUAL`/`__SHARED` (`hide_display`).
- **Secrets are never in the repo or chat**: `~/.config/simba-manual/screenshots.env` (SIMBA_USER, SIMBA_TOKEN, mode 600) and `state.json` there; dedicated test account; short-lived token. Never print or ask the user to paste them. Details in `CONTRIBUTING.md`.
- State 2026-12-01: `hub_login` and the three `lab_*` shots are current; `hub_spawn`/`hub_home`/`hub_token`/`hub_help` are the 2026-10-29 shots accepted as-is by the user (see Known open items). The `jupyterlab_*` images in `00-start` are from the old platform but show the same JupyterLab 4 UI — retake optional. Re-run after UI changes in `simba-t1/ui/vtbdesign`.

## Known open items

- Hub shots accepted as-is (user decision 2026-12-01): `hub_spawn` still shows the pre-2026-11-02 profile names ("Data Science environment", "Spark environment") — retake when convenient (`tools/screenshots.py login`, then `shoot hub_spawn`); `hub_home` shows the 40 GB (LARGE) quota tier; `hub_token` was cropped to the create card (the full page listed the admin login in existing tokens); `hub_help` (currently unreferenced) shows the 2026-10-29 FAQ/news.
- The mlflow pin (`mlflow==2.19.0` in `start-mlflow.sh`) and the `dash<3.0.0` pin in the dash notebook are unverified on the current images; the dask notebook now installs `dask[dataframe,distributed]` unpinned.
- Nothing has been executed in live profiles yet (use a test server or `tools/run_notebooks.sh`).
- Repo is pushed to GitHub (`vgarshin/simba_manual`, master). Platform switch done 2026-12-01: the hub mounts the manual read-only from the dedicated `simba-t1-manual-az1` bucket, refreshed daily by the `manual-sync` CronJob (`simba-t1/manualsync/manual-sync.yaml`); it tracks master while `MANUAL_REF` is empty — pin a release tag per RELEASING.md when the first tag exists.
- Verify the VS Code remote-connection flow on the current platform: `?token=` is rejected for browser/API access (302/403); the notebook assumes VS Code sends the token as an Authorization header.

## Working style

- Reply in English unless the user writes in Russian. Docs/notebooks: English with RU alongside for student-facing instructions.
- Minimal changes, match surrounding style. Do not commit or push unless asked. Keep the old repo untouched.
- Update `CHANGELOG.md` and this file when structure or process changes.
