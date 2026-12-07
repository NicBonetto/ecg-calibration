import neurokit2 as nk
import wfdb
import numpy as np

def preprocess_ecg(record_path, target_length=5000, fs=500):
    record = wfdb.rdrecord(record_path)
    signal = record.p_signal

    cleaned = np.zeros_like(signal)
    for lead_idx in range(12):
        cleaned[:, lead_idx] = nk.ecg_clean(
            signal[:, lead_idx],
            sampling_rate=fs
        )

    cleaned = (cleaned - cleaned.mean(axis=0)) / (cleaned.std(axis=0) + 1e-8)

    if len(cleaned) < target_length:
        pad = np.zeros((target_length - len(cleaned), 12))
        cleaned = np.vstack([cleaned, pad])
    else:
        cleaned = cleaned[:target_length]

    return cleaned.T
