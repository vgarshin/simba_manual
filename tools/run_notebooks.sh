#!/usr/bin/env bash
# Executes notebooks in a profile image, e.g.:
#   tools/run_notebooks.sh <registry>/<image>:<tag> notebooks/20-big-data
# Mounts the repo as __MANUAL and writes executed copies to /tmp/nbrun inside the container.
# Databases/Hadoop/Airflow notebooks need services of their profile; run them in a real spawned server instead.
set -euo pipefail
IMAGE=${1:?image}; DIR=${2:?notebook dir}
docker run --rm -v "$PWD":/home/jovyan/__MANUAL:ro "$IMAGE" bash -c '
  pip install -q papermill && mkdir -p /tmp/nbrun && rc=0
  for nb in /home/jovyan/__MANUAL/'"$DIR"'/*.ipynb; do
    echo "== $nb"; papermill --cwd /tmp/nbrun "$nb" /tmp/nbrun/$(basename "$nb") -k python3 || rc=1
  done; exit $rc'
