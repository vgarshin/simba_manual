# Changelog

## v2026.2 (2026-12-30)

### Home storage across instances

- Replaced shared quota figures with instructions for checking a home volume’s capacity and free space. Removed references to the old Home screenshot showing an obsolete quota.

### Free GLM model removed from the docs
- The free **GLM-5.3-Flash Free** model was a limited-time OpenCode Zen promotion and has been rotated out of the free catalog (upstream now lists other free models); the platform does not promise any free model.
- Removed the free-model claims from `docs/ai-agent.md`, `docs/troubleshooting.md`, `notebooks/50-ai/01_opencode_quickstart.ipynb` and `notebooks/50-ai/02_deepseek_harness.ipynb`; `tools/check.py` now guards `Flash Free` / `flash-free` as stale text (notebooks, README and docs).

### DeepSeek Harness opened to everyone
- New notebook `notebooks/50-ai/02_deepseek_harness.ipynb`: the **Data Science environment with DeepSeek Harness** profile (DS+AI toolkit + the DeepSeek agent harness; Web UI in the launcher and the `@DeepSeek Harness` persona in the Jupyter AI chat; no OpenCode in this profile). Includes a launcher screenshot (`images/50-ai/dsh_launcher.png`).
- The profile is open to all users since 2026-12-23 (was a pilot group); resources 3/4 CPU, 9G/12G RAM (guarantee/limit) — a step above the usual AI-agent environment.
- `profiles.yaml`: new `dsh` entry (order matches the spawn page); `manutils/envcheck.py`: new `dsh` check key (`dsh` CLI + LiteLLM key).
- `docs/profiles.md` note regenerated: only advanced CPU/RAM, GPU and the Hermes Agent remain group-restricted.

## v2026.1 (2026-12-02): restart of the manual for the T1 platform
- Moved to `simba_manual`; platform URL is now https://simba-gsom.pu.ru.
- Notebooks regrouped by topic into `notebooks/NN-topic/`, ASCII file names, standard header with profile and an environment check (`manutils/envcheck.py`).
- Added `notebooks/00_START_HERE.ipynb` (generated), `profiles.yaml`, docs: login, profiles, storage and quotas, AI agent, troubleshooting.
- Added AI agent quickstart notebook (`notebooks/50-ai`).
- Fixed: profile names (Databases #1/#2), stale PostgreSQL IP in the IPython SQL notebook, disk quota (20/40 GB, was 12 GB), `__MANUAL`/`__SHARED`/`__DATA` folder names, paths to data and helper scripts after regrouping.
- Retired: gpt4all chat-bot notebook (moved to `archive/`).
- Added checks (`tools/check.py`) and CI.
- Synced with the T1 platform state of 2026-12-01:
  - Profiles: the default is now **Data Science environment with AI agent** (the plain Data Science profile was merged into it) and **Spark environment with AI agent**; `profiles.yaml`, `manutils/envcheck.py`, notebook headers and the generated docs updated; short note about group-restricted profiles (advanced/GPU/experimental agents).
  - `docs/login.md` rewritten for Keycloak SPBU + Yandex.Passport (the Azure AD button was removed from the platform on 2026-11-06).
  - AI agent doc and 50-ai notebook: current model menu (DeepSeek V4.1 Flash (Cloud.ru) default, GLM-5.3-Flash, Qwen3.6 35B, Alice AI LLM Flash, plus free GLM-5.3-Flash Free); budget renewal wording without the fixed-Monday promise (the budget command shows the exact time).
  - Troubleshooting: 600 s spawn-timeout retry guidance, 60 s http-timeout row, AI-outage fallback to the free model.
  - Dask notebook installs dask (not preinstalled in the image); snippets: removed `s3_credentials.json` and `pyspark_with_s3.json` (students have no S3 credentials on T1), added `pyspark_session.json`.
  - Screenshots: new pipeline run (`hub_login`, `lab_launcher`, `lab_folders`, `lab_hub_menu`); stale `manual_*`, `remote_0-3` and old spawn-page env images removed; the remote notebook repointed to current shots, URL typo fixed (`?token=`).
  - `tools/check.py`: new stale-text guards (old profile names, old models, old login).
- Repo reorganised: `CLAUDE.md` renamed to `AGENTS.md`; `images/` grouped by notebook topic (`images/<topic>/`, automated shots stay in `images/shots/`); unreferenced legacy images, `archive/` and `snippets/` removed.
- Platform delivery switched (2026-12-01): the hub no longer clones the manual at every server start — it mounts a dedicated bucket read-only as `__MANUAL`, refreshed daily by the `manual-sync` CronJob from this repo (default branch until the first release tag); README/RELEASING updated.
- Read-only `__MANUAL` wording synced into all 22 notebook headers, `docs/storage-and-quotas.md`, `docs/troubleshooting.md` and the generated `00_START_HERE.ipynb`; AGENTS.md delivery/Help sections brought up to date. First tagged release; the platform pins it via `MANUAL_REF`.
