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
