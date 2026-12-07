import numpy as np


def fix(photo):
    photo = np.asarray(photo, dtype=float)

    channel_means = photo.mean(axis=(0, 1))
    target_mean = channel_means.mean()

    scales = np.divide(
        target_mean,
        channel_means,
        where=channel_means > 0
    )

    corrected = photo * scales

    return np.clip(corrected, 0, 255)