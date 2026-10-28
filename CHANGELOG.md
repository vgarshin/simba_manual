# Changelog

## Unreleased (restart of the manual for T1 platform)
- Moved to `simba_manual`; platform URL is now https://simba-gsom.pu.ru.
- Notebooks regrouped by topic into `notebooks/NN-topic/`, ASCII file names, standard header with profile and an environment check (`manutils/envcheck.py`).
- Added `notebooks/00_START_HERE.ipynb` (generated), `profiles.yaml`, docs: login, profiles, storage and quotas, AI agent, troubleshooting.
- Added AI agent quickstart notebook (`notebooks/50-ai`).
- Fixed: profile names (Databases #1/#2), stale PostgreSQL IP in the IPython SQL notebook, disk quota (20/40 GB, was 12 GB), `__MANUAL`/`__SHARED`/`__DATA` folder names, paths to data and helper scripts after regrouping.
- Retired: gpt4all chat-bot notebook (moved to `archive/`).
- Added checks (`tools/check.py`) and CI.
