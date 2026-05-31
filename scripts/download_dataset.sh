#!/bin/bash

set -e

BASE_URL="https://physionet.org/files/ecg-arrhythmia/1.0.0/"
DEST="data/ecg-arrhythmia"

echo "Creating data directory at $DEST..."
mkdir -p "$DEST"

echo "Starting download from PhysioNet..."
wget \
  --recursive \
  --continue \
  --no-parent \
  --cut-dirs=4 \
  --no-host-directories \
  --directory-prefix="$DEST" \
  "$BASE_URL"

echo "Done. Data saved to $DEST"
