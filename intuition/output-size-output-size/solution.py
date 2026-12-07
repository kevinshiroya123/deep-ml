def out_size(n, window, pad, step):
    return max(0, (n + 2 * pad - window) // step + 1)