def average(scores):
    """Return the average of a list of scores, or None if there are no scores."""
    if not scores:
        return None
    return sum(scores) / len(scores)
