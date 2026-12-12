# Course image for FLamby: Python 3.10, PyTorch 2.3.1 (CUDA 12.1 build, runs on
# GPU if one is visible and on CPU otherwise), and the dependencies for Fed-Heart-Disease, Fed-TCGA-BRCA, Fed-ISIC2019 and Fed-IXI.
#
# Build:  docker build -t flamby-course .
# Use:    see "Course environment" in README.md
#         (add --gpus all to docker run to use an NVIDIA GPU)
#
# Every Python package comes from requirements/course.lock (exact versions and
# hashes). To change a dependency, edit requirements/course.in, run
# requirements/compile.sh, rebuild, and log the change in CHANGES.md.

# python:3.10.22-slim (Debian 13), pinned by digest.
FROM python:3.10-slim@sha256:6ff506466f8b1e981719b468cc0023b8ef000b983cdec0eafe119d01f379e31d

ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NO_ALBUMENTATIONS_UPDATE=1

RUN useradd --create-home --uid 1000 flamby \
 && mkdir /data && chown flamby:flamby /data

WORKDIR /opt/flamby

# Dependencies first, so code changes don't invalidate this (large) layer.
COPY requirements/course.lock requirements/course.lock
RUN pip install --require-hashes --no-deps -r requirements/course.lock

# The Fed-ISIC2019 download script shells out to wget and unzip.
RUN apt-get update \
 && apt-get install -y --no-install-recommends wget unzip ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# FLamby itself, editable: the download scripts write their
# dataset_location.yaml files inside the package directory, so it must stay
# writable by the flamby user.
COPY . .
RUN pip install --no-deps --no-build-isolation -e . \
 && chown -R flamby:flamby /opt/flamby \
 && pip check

USER flamby
VOLUME ["/data"]
CMD ["bash"]
