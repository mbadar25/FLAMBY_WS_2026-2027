# Changes relative to upstream FLamby

This repository is derived from [owkin/FLamby](https://github.com/owkin/FLamby) at commit
[`edacf54d5211520583b0133d55ac39b6fda8324b`](https://github.com/owkin/FLamby/commit/edacf54d5211520583b0133d55ac39b6fda8324b)
(2024-06-19), tagged `upstream-base` here. Run `git log upstream-base..HEAD` to see every change
made since.

## Rules for maintainers

- One fix per commit. The commit message says what broke, how it showed up (error message,
  platform, versions) and what was changed.
- Every fix commit adds an entry to this file in the same commit, newest first.
- Fixes go into this repository directly. Do not ask students to patch their own copies or to
  install the upstream `flamby` package.
- When a fix changes dependencies, update the lockfile and the Docker image in the same commit
  and note the new image tag in the entry.

## Entry template

```
### YYYY-MM-DD: <short title>
- Commit: <short hash>
- Problem: <what failed, where, with which versions>
- Fix: <what was changed, files touched>
- Affects: <datasets / strategies / install path affected>
```

## Log

### 2026-12-29: Intro notebook: 30 rounds, FedProx and a summary bar chart
- Problem: the notebook compared only FedAvg with pooled and local training, and had no summary
  chart like Figure 2 of the FLamby paper.
- Fix: doubled the number of rounds (15 to 30), added FedProx (FLamby's class, `mu = 0.01`), added
  a bar chart of the average accuracy per training method, and updated the text and exercise 3.
  Outputs re-run in the course image (CPU), with Jupyter installed temporarily.
- Affects: the notebook only. FedAvg now trains about twice as much as the pooled model, and its
  results are no longer directly comparable with the published 15-round numbers.

### 2026-12-29: Intro notebook: correct the note on standardization
- Problem: section 3 of `notebooks/intro_flamby.ipynb` said FLamby always standardizes per hospital.
  With `pooled=True` it uses the training statistics of all hospitals together.
- Fix: corrected the sentence. No code or results changed.
- Affects: documentation only.

### 2026-12-27: Add the "Intro FLamby" notebook
- Problem: students had no guided first example for the introduction session.
- Fix: added `notebooks/intro_flamby.ipynb` (pooled, local and FedAvg training on
  Fed-Heart-Disease, with exercises; outputs saved, run on CPU, not run in the course image).
  Linked from the README "Course environment" section.
- Affects: documentation only. Jupyter is not in the lockfile or the Docker image.

### 2026-12-12: Add student data-access guide
- Problem: students had no single place telling them which licences they accept, what they may do
  with each dataset, and how to download it in the course image.
- Fix: added `DATA_ACCESS.md` (licences and rules for Fed-Heart-Disease, Fed-TCGA-BRCA, Fed-IXI and
  Fed-ISIC2019, download commands, sizes, what to do when a link breaks, and short generic
  steps for the Kaggle CLI and IEEE DataPort, which none of the four datasets use). Linked from the
  README "Course environment" section.
- Affects: documentation only.

### 2026-12-12: Docker image: add wget and unzip
- Problem: `download_isic.py` runs `wget`, `unzip` and `rm` through `os.system`. The slim base image
  has neither `wget` nor `unzip`, so the Fed-ISIC2019 download could not run inside the course image.
- Fix: `Dockerfile` installs `wget`, `unzip` and `ca-certificates` with apt, after the Python
  dependency layer (so that layer stays cached). Python packages and the lockfile are unchanged.
- Affects: course Docker image (rebuild needed); Fed-ISIC2019 download.

### 2026-12-12: Fed-ISIC2019: download links moved
- Problem: `download_isic.py` fetched from `https://isic-challenge-data.s3.amazonaws.com/2019/`.
  That location now answers with a small HTML page ("This file has moved", about 400 bytes) instead
  of the files, so `wget` saved HTML as `ISIC_2019_Training_Input.zip` and the script stopped with
  "Zip file corrupted".
- Fix: the three URLs now use `https://isic-archive.s3.amazonaws.com/challenges/2019/`. Checked in
  the course image: the zip (9.77 GB), metadata and ground-truth links return the real files, and
  the download starts (first bytes are a zip header). The full 9.8 GB download and the processing
  steps after it were not run.
- Affects: Fed-ISIC2019 download.

### 2026-12-12: Fed-IXI: download link returned HTTP 403
- Problem: `flamby.datasets.fed_ixi.dataset_creation_scripts.download` failed with
  `403 Client Error: Forbidden` for `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/7kd5wj7v7p-3.zip`.
  That is an internal Mendeley Data cache link; the comment above it already warned that it changes.
- Fix: `DATASET_URL` in `flamby/datasets/fed_ixi/common.py` is now the public Mendeley endpoint
  `https://data.mendeley.com/public-api/zip/7kd5wj7v7p/download/3` (same dataset, doi
  10.17632/7kd5wj7v7p.3, same 465 MB zip, redirects to a fresh signed link). `FOLDER` is now the
  fixed string `7kd5wj7v7p-3` because it used to be derived from the URL; `download.py` saves the
  archive as `<FOLDER>.zip`. Checked in the course image: download and extraction work, and
  `FedIXITiny(center=0, train=True)` loads (249 samples, image 1x48x60x48).
- Affects: Fed-IXI download.

### 2026-12-12: Add pinned course environment (lockfile and Docker image)
- Problem: upstream gives no reproducible environment. `setup.py` leaves most versions open, so a
  fresh install today resolves to different packages than the ones upstream tested, and
  `pip install -e .[all_extra]` mixes in datasets the course does not use.
- Fix: added `requirements/course.in` (FLamby with the `heart`, `tcga`, `isic2019`, `ixi` and
  `tests` extras, torch 2.3.1 and torchvision 0.18.1 from PyPI, `numpy<2`) and
  `requirements/course.lock` (97 packages, exact versions and hashes), compiled by
  `requirements/compile.sh` with uv 0.7.13 for Linux x86_64 / Python 3.10, with PyPI frozen at
  upstream's last commit date (2024-06-20). Added `Dockerfile` (python:3.10-slim pinned by digest,
  installs only from the lock with `--require-hashes`, runs `pip check`, non-root user) and
  `.dockerignore`. README gained a "Course environment" section.
- Details: torch 2.3.1 is the CUDA 12.1 build, so the same image uses an NVIDIA GPU when one is
  visible (`docker run --gpus all`) and falls back to CPU otherwise. Image size about 9.6 GB.
  Python 3.10, PyTorch 2.3.1, MONAI 1.3.1, numpy 1.26.3, opacus 1.4.1.
- Affects: how students install. Fed-Camelyon16, Fed-KITS19 and Fed-LIDC-IDRI are not in the
  pinned environment.

### 2026-12-12: test_fed_adam: tolerance for GPU rounding noise
- Problem: `test_fed_adam[43-betas1-1e-08]` failed on a GPU (`assert all(...)` False) but passed on
  CPU. The test compares `FedAdam`, which trains on the GPU, with a CPU reference `torch.optim.Adam`
  using `np.allclose` with the default `atol=1e-8`. Measured maximum weight difference on the GTX
  1660 Ti: 1.1e-7 (float64) for the `eps=1e-8` case, 2e-10 and 6e-13 for the other two. GPU
  summation order differs from the CPU and Adam with a tiny `eps` amplifies it. Not a bug in FedAdam.
- Fix: `np.allclose(w1, w2, atol=1e-6)` in `tests/strategies/test_fed_adam.py`, with a comment.
  All three parametrizations pass on both GPU and CPU.
- Affects: test suite only, on GPU machines.

### 2026-12-12: Strategy tests: move weights to CPU before .numpy()
- Problem: on a machine with a GPU, 11 tests failed with
  `TypeError: can't convert cuda:0 device type tensor to numpy` (`test_fed_adam` x3,
  `test_fed_prox_algorithm` x4, `test_scaffold_algorithm` x4). The strategies train on the GPU when
  one is available, and the tests call `p.detach().numpy()` on the resulting weights. Upstream CI
  has no GPU, so this never showed there. Found by running the suite in the course image with
  `--gpus all` (torch 2.3.1+cu121, GTX 1660 Ti).
- Fix: `p.detach().numpy()` became `p.detach().cpu().numpy()` in `tests/strategies/test_fed_adam.py`,
  `test_fed_prox.py` and `test_scaffold.py` (8 lines). No effect on CPU-only runs.
- Affects: test suite only, on GPU machines. Library code is unchanged.

### 2026-12-12: Fed-IXI: replace AddChannel removed in MONAI 1.3
- Problem: `from flamby.datasets.fed_ixi import ...` failed with
  `ImportError: cannot import name 'AddChannel' from 'monai.transforms'`. The `ixi` extra does
  not pin MONAI; `AddChannel` was deprecated in MONAI 0.8 and removed in 1.3, and the
  pinned environment resolves to MONAI 1.3.1.
- Fix: `flamby/datasets/fed_ixi/dataset.py` now uses
  `EnsureChannelFirst(channel_dim="no_channel")`. Under MONAI 1.2.0 (where both exist) the old and
  new image and label pipelines give bit-identical tensors (checked on random 83x44x55 volumes),
  so results are unchanged. Also works on newer MONAI.
- Affects: Fed-IXI.

### 2026-12-12: Stop setup.py from running a hidden pip install
- Problem: `setup.py` overrode `install`, `develop` and `egg_info` to run
  `pip install large-image-source-openslide --find-links https://girder.github.io/large_image_wheels`
  every time. In a clean `python:3.10-slim` container, `pip install --no-deps -e .` installed
  `large-image 1.37.0`, `large-image-source-openslide 1.37.0`, `openslide-python` and
  `openslide-bin`: unpinned, from outside PyPI, and needed only by Fed-Camelyon16. This made a
  lockfile impossible to enforce.
- Fix: removed the three custom command classes from `setup.py`; added a comment there with the
  manual command for Fed-Camelyon16 users. Verified that `pip install --no-deps -e .` now installs
  only `flamby`.
- Affects: install of every dataset. Fed-Camelyon16 users must install
  `large-image-source-openslide` by hand.

### 2026-12-12: Import and attribution
- Problem: none. Initial import of upstream FLamby with full history.
- Fix: added second copyright line to `LICENSE`; added derivation and non-affiliation notice to
  `README.md`; added this file.
- Affects: documentation only, no code changes.
