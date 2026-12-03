def target(correct, classes, doubt):
    probabilities = [doubt / classes] * classes
    probabilities[correct] += 1 - doubt
    return probabilities