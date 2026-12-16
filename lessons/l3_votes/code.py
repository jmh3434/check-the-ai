def count_votes(votes):
    """Count how many votes each choice got."""
    counts = {}
    for vote in votes:
        counts[vote] = counts.get(vote, 0) + 1
    return counts
