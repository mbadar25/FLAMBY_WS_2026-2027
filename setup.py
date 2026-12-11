from setuptools import find_packages, setup

# Fed-Camelyon16 (histolab) also needs large-image-source-openslide, which is
# not on PyPI. Upstream installed it from setup.py on every install/egg_info
# run; that bypassed --no-deps and lockfiles. Install it by hand if you need
# Fed-Camelyon16:
#   pip install large-image-source-openslide \
#       --find-links https://girder.github.io/large_image_wheels
camelyon16 = [
    "google-api-python-client",
    "google-auth-httplib2",
    "google-auth-oauthlib",
    "histolab",
    "openslide-python",
    "requests",
    "transformers",
]
heart = ["wget"]
isic2019 = ["albumentations", "efficientnet-pytorch", "requests", "wget"]
ixi = ["monai", "nibabel"]
kits19 = ["batchgenerators", "nibabel==3.2.2", "nnunet==1.7.0"]
lidc = [
    "dask",
    "dicom-numpy",
    "networkx",
    "nibabel==3.2.2",
    "pydicom",
    "scipy",
    "scikit-image",
]
tcga = ["lifelines"]
docs = [
    "albumentations",
    "batchgenerators",
    "dask",
    "dicom-numpy",
    "efficientnet-pytorch",
    "google-api-python-client",
    "google-auth-httplib2",
    "google-auth-oauthlib",
    "histolab",
    "lifelines",
    "matplotlib",
    "monai==1.2.0",
    "nnunet==1.7.0",
    "pydicom",
    "requests",
    "scipy",
    "sphinx",
    "sphinx-rtd-theme",
]
tests = ["albumentations", "pytest"]
all_extra = camelyon16 + heart + isic2019 + ixi + kits19 + lidc + tcga + docs + tests

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="flamby",
    version="0.0.1",
    python_requires=">=3.8.0",
    license="MIT",
    classifiers=[
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Intended Audience :: Science/Research",
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
    ],
    install_requires=[
        "argparse",
        "numpy",
        "pandas",
        "pre-commit",
        "scikit-learn",
        "scipy",
        "seaborn",
        "setuptools>=65.5.1",
        "tensorboard",
        "torch>=1.13.1",
        "torchvision",
        "tqdm",
        "umap-learn",
        "opacus",
    ],
    extras_require={
        "cam16": camelyon16,
        "heart": heart,
        "isic2019": isic2019,
        "ixi": ixi,
        "kits19": kits19,
        "lidc": lidc,
        "tcga": tcga,
        "all_extra": all_extra,
        "docs": docs,
        "tests": tests,
    },
    description="FLamby: A cross-silo Federated Learning Benchmark.",
    long_description=long_description,
    author="FL-datasets team",
    author_email="unknown",
    packages=find_packages(),
    include_package_data=True,
)
