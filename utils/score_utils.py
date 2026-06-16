def calculate_average(scores):
    valid_scores = [s for s in scores if isinstance(s, (int, float))]
    if not valid_scores:
        return 0.0
    return sum(valid_scores) / len(valid_scores)