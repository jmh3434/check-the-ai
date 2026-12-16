def count_votes(votes):
    """Count how many votes each choice got, ignoring case, extra spaces and blanks."""
    counts = {}
    for vote in votes:
        choice = vote.strip().lower()
        if choice:
            counts[choice] = counts.get(choice, 0) + 1
    return counts
