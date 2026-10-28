# Releasing

1. `python3 tools/build_docs.py && python3 tools/check.py` must pass.
2. Run the execution test for changed notebooks (see CONTRIBUTING.md).
3. Update `CHANGELOG.md`, then tag: `git tag v2026.2 && git push origin v2026.2` (version = year + running number).
4. Platform side (`simba-t1/helm/jupyterhub/simbaconfig.yaml`, init containers that clone the manual): clone the tag
   `git clone --depth 1 --branch v2026.2 <repo-url> /tmp/manual`
   Moving users to a new release = change this tag and run the GitLab `deploy` job.
5. The init container copies with `mv /tmp/manual/*`, so dotfiles (`.github`) are not delivered to users: that is intended.
