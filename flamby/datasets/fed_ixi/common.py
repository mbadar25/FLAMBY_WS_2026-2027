import torch

from flamby.datasets.fed_ixi.dataset import FedIXITiny

NUM_CLIENTS = 3
BATCH_SIZE = 2

SEEDS = [0, 10, 20, 30, 40]
NUM_EPOCHS_POOLED = 10
LR = 0.001

Optimizer = torch.optim.AdamW

FedClass = FedIXITiny

# Mendeley Data "IXI Sample Dataset" (doi 10.17632/7kd5wj7v7p.3), version 3. This endpoint
# redirects to a short-lived signed link. Do not hard-code the S3 cache URL it points to:
# it stopped working (HTTP 403).
DATASET_URL = "https://data.mendeley.com/public-api/zip/7kd5wj7v7p/download/3"
FOLDER = "7kd5wj7v7p-3"  # name of the archive and of its top-level folder


def get_nb_max_rounds(num_updates, batch_size=BATCH_SIZE):
    return (450 // NUM_CLIENTS // batch_size) * NUM_EPOCHS_POOLED // num_updates
