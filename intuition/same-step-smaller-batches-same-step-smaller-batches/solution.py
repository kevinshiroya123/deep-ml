def big_batch_slope(batch_slopes, batch_sizes):
    total = sum(
        slope * size
        for slope, size in zip(batch_slopes, batch_sizes)
    )
    return total / sum(batch_sizes)