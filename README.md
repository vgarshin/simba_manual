# SimBA JupyterHub Manual

Manual and demo notebooks for students of GSOM SPbU on the **SimBA** platform: https://simba-gsom.pu.ru
Мануал и демо-ноутбуки для студентов ВШМ СПбГУ на платформе **SimBA**.

On the platform this repository is downloaded into your home folder as `__MANUAL` at every server start (changes there are lost, copy notebooks before editing).
На платформе репозиторий загружается в папку `__MANUAL` при каждом запуске сервера (изменения не сохраняются).

## Quick start / Быстрый старт
1. Log in and start a server: [docs/login.md](docs/login.md).
2. Open `__MANUAL/notebooks/00_START_HERE.ipynb`: the table shows which notebook needs which profile.
3. Learn the folders and the disk quota: [docs/storage-and-quotas.md](docs/storage-and-quotas.md).
4. Something went wrong: [docs/troubleshooting.md](docs/troubleshooting.md).

## Profiles / Профили
See [docs/profiles.md](docs/profiles.md). Not sure? Keep the default **Data Science environment with AI agent**: it fits most tasks and already includes the AI agent.

## Contents / Содержание
| Folder | What |
|:---|:---|
| `notebooks/00-start` | JupyterLab, running code, Bash, installing packages (any profile) |
| `notebooks/10-data-science` | Dash, scraping, Selenium, MLflow, Streamlit |
| `notebooks/20-big-data` | Spark, Dask, Hadoop (Map-Reduce, Hive, HBase) |
| `notebooks/30-databases` | PostgreSQL, IPython SQL, MongoDB, ClickHouse |
| `notebooks/40-orchestration` | Airflow |
| `notebooks/50-ai` | AI agent (OpenCode) quickstart |
| `notebooks/60-languages` | R, C++ |
| `notebooks/90-remote` | Work from VS Code |
| `docs/` | Login, profiles, storage and quotas, AI agent, troubleshooting |
| `data/`, `images/`, `manutils/` | Sample data, screenshots (`images/<topic>/` mirrors the notebook topics, `images/shots/` is the automated pipeline output), helper scripts |
| `profiles.yaml`, `tools/`, `.github/` | Maintainers: profile registry, doc generator and checks, CI. See [CONTRIBUTING.md](CONTRIBUTING.md) |

Jupyter documentation: https://jupyterlab.readthedocs.io/
