# Maintaining the manual

## Rules for notebooks
- Put a notebook in the folder that matches its topic; file names are `NN_snake_case.ipynb` (ASCII, no spaces).
- Start with the standard header: a `manual-header` markdown cell (profile, prerequisites) and a `manual-envcheck` code cell calling `envcheck.check('<key>')`. Keys are listed in `manutils/envcheck.py`.
- Profile names must match `profiles.yaml`, which must match `display_name` in `simba-t1/helm/jupyterhub/simbaconfig.yaml`. If a profile is renamed on the platform, change `profiles.yaml`, `manutils/envcheck.py`, then search the notebooks for the old name.
- Refer to shipped files by absolute path `/home/jovyan/__MANUAL/data/...`, not `./data/...` (notebooks live in subfolders). Images in markdown use relative `../../images/<topic>/...`, where `<topic>` mirrors the notebook's topic folder (`images/shots/` for the automated screenshots).
- Never hardcode hosts or IPs: use service names or env variables (`POSTGRESQL_HOST`-style). Never commit credentials, outputs with tokens or personal data.
- Clear outputs of cells that contain tokens or paths of real users before committing.

## Checks
```bash
python3 tools/check.py            # structure, links, headers, outputs; also runs in CI
python3 tools/build_docs.py       # regenerates docs/profiles.md and notebooks/00_START_HERE.ipynb
tools/run_notebooks.sh <profile-image> notebooks/30-databases   # execution test, see below
```
`tools/run_notebooks.sh` executes notebooks with papermill inside a profile image; run it before each release for the notebooks of that profile (images are in a private registry, so this is not in public CI).

## Releases
The platform should clone a **tag**, not `master`, so a bad push cannot break a live course. See [RELEASING.md](RELEASING.md).

## Screenshots (Playwright)
Setup once: `python3 -m venv ~/.venvs/simba-shots && ~/.venvs/simba-shots/bin/pip install playwright pyyaml` (uses the system Google Chrome, no browser download).

Secrets are kept **outside the repo** in `~/.config/simba-manual/` (directory `chmod 700`, files `chmod 600`):
```bash
mkdir -p ~/.config/simba-manual && chmod 700 ~/.config/simba-manual
cp tools/screenshots.env.example ~/.config/simba-manual/screenshots.env
chmod 600 ~/.config/simba-manual/screenshots.env
$EDITOR ~/.config/simba-manual/screenshots.env     # fill SIMBA_USER and SIMBA_TOKEN yourself
```
- Use a **dedicated test account**, not a student's or your own. Create the token at `/hub/token` while logged in as that account, with a short expiry (e.g. 7 days) and a note "manual screenshots"; revoke it when done.
- Never paste the account password or the token into chat, issues or commits. `tools/screenshots.py` refuses to read an env file that is group/world readable and never prints secrets. `.gitignore` also blocks `*.env` and `state.json`.
- `python3 tools/screenshots.py login` opens a browser: you sign in by hand (MFA works); the session is stored in `~/.config/simba-manual/state.json` and reused for hub pages until it expires.

Run with the venv python: `~/.venvs/simba-shots/bin/python tools/screenshots.py shoot [name ...]` (catalogue in `tools/shots.yaml`, output `images/shots/<name>.png`). Lab shots start the test user's server with the profile given in `shots.yaml` (it uses cluster resources and counts towards the AI budget only if the agent is used); stop it afterwards from the hub.
