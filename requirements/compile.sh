#!/bin/sh
# Regenerates requirements/course.lock inside a clean Linux container so the
# lock matches the Docker image (linux/amd64, Python 3.10).
# Run from the repository root:  sh requirements/compile.sh
#
# EXCLUDE_NEWER freezes PyPI at upstream FLamby's last commit (edacf54,
# 2024-06-19), so we get the versions upstream was tested against.
# Move it forward only together with a documented fix in CHANGES.md.
set -eu
EXCLUDE_NEWER="2024-06-20T00:00:00Z"
UV_VERSION="0.7.13"

docker run --rm -v "$(pwd):/src" -w /src python:3.10-slim sh -c "
  pip install -q uv==${UV_VERSION} &&
  uv pip compile requirements/course.in \
    --python-version 3.10 \
    --python-platform x86_64-manylinux_2_28 \
    --exclude-newer ${EXCLUDE_NEWER} \
    --index-url https://pypi.org/simple \
    --no-emit-package flamby \
    --generate-hashes \
    --emit-index-url \
    --custom-compile-command 'sh requirements/compile.sh' \
    -o requirements/course.lock
"
