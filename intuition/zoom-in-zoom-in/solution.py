def between(square, fx, fy):
    top = (
        (1 - fx) * square[0][0]
        + fx * square[0][1]
    )

    bottom = (
        (1 - fx) * square[1][0]
        + fx * square[1][1]
    )

    return (1 - fy) * top + fy * bottom