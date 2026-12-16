def average(scores):
    """Return the average of a list of scores."""
    total = 0
    for score in scores:
        total += score
    return total // len(scores)
