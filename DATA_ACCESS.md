# Getting the datasets (guide for students)

This course uses four FLamby datasets: **Fed-Heart-Disease, Fed-TCGA-BRCA, Fed-ISIC2019 and
Fed-IXI**. This page tells you what each one needs before you can use it, what you are
allowed to do with it, and how to download it in the course Docker image.

We do not host any data. Everyone downloads their own copy from the original source and
accepts the licence themselves.

## 1. Before you start

- Use the course image (see "Course environment" in the [README](README.md)). Start it with a
  volume so the data survives between runs, for example:

  ```bash
  docker run -it --rm --gpus all -v flamby-data:/data flamby-course:dev   # drop --gpus all without an NVIDIA GPU
  ```

  Everything below is typed inside that container. Data goes to `/data/<dataset>`.
- None of the four datasets needs an account, a Kaggle token or an IEEE DataPort login. You
  only need an internet connection and enough disk space.
- Each download script first shows the licence link and asks you to accept it. Read the link,
  then type `y`. Your answer is saved in the container, so it asks again in a fresh container.
- Do not try to identify people in the data, and do not share the downloaded data (see the
  rules in section 3).

## 2. The four datasets

| Dataset | Size | Account needed | Licence | Download |
|---|---|---|---|---|
| Fed-Heart-Disease | under 1 MB | no | CC BY 4.0 | script |
| Fed-TCGA-BRCA | in the repository | no | GDC data access policy (open-access data only) | none |
| Fed-IXI (IXI Tiny) | 465 MB | no | CC BY-SA 3.0 | script |
| Fed-ISIC2019 | 9.8 GB zip, about 25 GB free space needed | no | CC BY-NC 4.0 (plus HAM10000 terms) | script |

### Fed-Heart-Disease

```bash
python -m flamby.datasets.fed_heart_disease.dataset_creation_scripts.download --output-folder /data/heart
```

Four small files (Cleveland, Hungarian, Switzerland, VA) from the UCI repository. The script
checks their MD5 hashes. Licence: CC BY 4.0, so attribute the original authors (Janosi,
Steinbrunn, Pfisterer, Detrano, 1988, UCI Machine Learning Repository).

### Fed-TCGA-BRCA

Nothing to download: the preprocessed clinical table (`brca.csv`) is part of this repository. The
first time you use it, the code asks you to accept the terms. The data come from The Cancer
Genome Atlas through the GDC portal; only the unrestricted clinical data are used, not the
genetic data. The GDC policy requires that you **do not try to identify individual
participants**. Terms: <https://gdc.cancer.gov/access-data/data-access-processes-and-tools>

### Fed-IXI (IXI Tiny)

```bash
python -m flamby.datasets.fed_ixi.dataset_creation_scripts.download --output-folder /data/ixi
```

Downloads and unzips the 465 MB IXI Tiny archive from Mendeley Data. Licence: CC BY-SA 3.0. You
must acknowledge the source (<https://brain-development.org/ixi-dataset/>) and cite the TorchIO
paper (Pérez-García, Sparks, Ourselin, arXiv:2003.04696). Anything you build from it that you
share has to carry the same licence.

### Fed-ISIC2019

First read and accept the terms on both pages:

- ISIC 2019 challenge data: <https://challenge.isic-archive.com/data/#2019>
- HAM10000 (part of ISIC 2019): <https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DBW86T>

```bash
python flamby/datasets/fed_isic2019/dataset_creation_scripts/download_isic.py --output-folder /data/isic
```

The download is 9.8 GB and takes a while; after it the script unzips the images and prints
`Download OK` when it finds all 23,247 of them. Keep about 25 GB free, because the zip, the
unzipped images and the processed copies exist side by side at some point. Then resize the images with
`python flamby/datasets/fed_isic2019/dataset_creation_scripts/resize_images.py` (see
`flamby/datasets/fed_isic2019/README.md`; check its options first). Licence: **CC BY-NC
4.0**, which means non-commercial use only, with attribution.

## 3. Rules that apply to all of them

1. Accept the licence yourself, using the links above.
2. Use the data for the course only.
3. Do not redistribute the data: no uploading to GitHub, shared drives or messengers. Share code,
   not data.
4. Do not try to re-identify any person in the data.
5. Cite the data sources and the FLamby paper in your report. The FLamby citation is required for
   every student report:

   > Ogier du Terrail et al. *FLamby: Datasets and Benchmarks for Cross-Silo Federated Learning in
   > Realistic Healthcare Settings.* NeurIPS 2022 Datasets and Benchmarks. BibTeX in the
   > [README](README.md#citing-flamby).

   The full citations of each dataset are in `flamby/datasets/<dataset>/README.md`.

## 4. If a download fails

Dataset links change over time (IXI and ISIC both moved after the upstream project was last
updated). If a script ends with an error such as `403`, `404` or `Zip file corrupted`:

- Check your connection and disk space, then run the script again. The Heart script skips files it
  already has; the others start the download over.
- If it still fails, tell your TA with the exact error message. Do not edit the scripts yourself.
  The TAs fix links in this repository and record the fix in [CHANGES.md](CHANGES.md), and
  you then pull the new version.

## 5. Other sources you may meet: Kaggle and IEEE DataPort

The four datasets above do not use either. If a later assignment hands you a dataset hosted
there, the general steps are:

**Kaggle** (the Kaggle command-line tool is not part of the pinned environment, so install it
in a separate virtual environment or on your own machine):

1. Create a free Kaggle account and open the dataset page. Accept its rules or licence there if
   it asks.
2. Account settings, section "API", "Create New Token". This downloads `kaggle.json`. Put it at
   `~/.kaggle/kaggle.json` and run `chmod 600 ~/.kaggle/kaggle.json`. Never commit it to Git.
3. `pip install kaggle`, then `kaggle datasets download -d <owner>/<dataset> -p /data/<name> --unzip`
   (competition data: `kaggle competitions download -c <name>`, after joining the competition on
   the website).

**IEEE DataPort**:

1. Create a free IEEE account and sign in at <https://ieee-dataport.org>.
2. Open the dataset page and read its licence. Some datasets are open access and some need a
   paid IEEE DataPort subscription; ask your instructor before paying for anything.
3. Download from the browser and copy the file into the container's `/data` volume (for example
   `docker cp file.zip <container>:/data/`).

The exact buttons on these sites change; if something differs from this page, follow the site and
tell your TA so this page can be corrected.
