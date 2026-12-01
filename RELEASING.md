# Releasing

1. `python3 tools/build_docs.py && python3 tools/check.py` must pass.
2. Run the execution test for changed notebooks (see CONTRIBUTING.md).
3. Update `CHANGELOG.md`, then tag: `git tag v2026.2 && git push origin v2026.2` (version = year + running number).
4. Platform side (`simba-t1`): the `manual-sync` CronJob (`manualsync/manual-sync.yaml`) clones the repo daily and syncs it into the dedicated bucket that every pod mounts read-only as `__MANUAL`. It tracks the default branch while `MANUAL_REF` is empty. Moving users to a new release = set `MANUAL_REF` to the tag in the manifest and run the GitLab `deploy` job (the deploy's seed run syncs immediately; otherwise the next daily run picks it up).
5. Dotfiles (`.github`, `.gitignore`) are not delivered to users: the sync excludes them on purpose.
