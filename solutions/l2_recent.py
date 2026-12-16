def recent(scores, n):
    """Return the last n scores."""
    if n <= 0:
        return []
    return scores[-n:]
