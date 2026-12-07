import numpy as np


def simple_conv2d(input_matrix, kernel, padding, stride):
    input_matrix = np.asarray(input_matrix, dtype=float)
    kernel = np.asarray(kernel, dtype=float)

    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    padded = np.pad(
        input_matrix,
        ((padding, padding), (padding, padding)),
        mode="constant",
        constant_values=0
    )

    output_height = (
        input_height + 2 * padding - kernel_height
    ) // stride + 1

    output_width = (
        input_width + 2 * padding - kernel_width
    ) // stride + 1

    output_matrix = np.zeros(
        (output_height, output_width),
        dtype=float
    )

    for row in range(output_height):
        for col in range(output_width):
            start_row = row * stride
            start_col = col * stride

            patch = padded[
                start_row:start_row + kernel_height,
                start_col:start_col + kernel_width
            ]

            output_matrix[row, col] = np.sum(
                patch * kernel
            )

    return output_matrix