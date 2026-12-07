def sees(widths, steps):
    field = 1
    jump = 1

    for width, step in zip(widths, steps):
        field += (width - 1) * jump
        jump *= step

    return field
    