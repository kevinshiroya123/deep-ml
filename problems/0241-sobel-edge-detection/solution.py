import numpy as np


def sobel_edge_detection(image):
    # Validate and convert before doing signed arithmetic.
    try:
        if np.iscomplexobj(image):
            return -1

        image = np.asarray(image, dtype=float)
    except (TypeError, ValueError, OverflowError):
        return -1

    if image.ndim != 2:
        return -1

    height, width = image.shape

    if height < 3 or width < 3:
        return -1

    if not np.isfinite(image).all():
        return -1

    if np.any(image < 0) or np.any(image > 255):
        return -1

    kernel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])

    kernel_y = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ])

    magnitude = np.zeros(
        (height - 2, width - 2),
        dtype=float
    )

    for row in range(height - 2):
        for col in range(width - 2):
            patch = image[row:row + 3, col:col + 3]

            gx = np.sum(patch * kernel_x)
            gy = np.sum(patch * kernel_y)

            magnitude[row, col] = np.hypot(gx, gy)

    maximum = magnitude.max()

    if maximum == 0:
        return np.zeros_like(magnitude, dtype=int).tolist()

    normalized = magnitude * (255.0 / maximum)

    return np.rint(normalized).astype(int).tolist()