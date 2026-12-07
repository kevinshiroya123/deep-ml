def blur(row):
    return [
        (row[i - 1] + row[i] + row[i + 1]) / 3
        for i in range(1, len(row) - 1)
    ]