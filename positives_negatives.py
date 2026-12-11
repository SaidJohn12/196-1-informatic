def count_positives_sum_negatives(numbers):
    if not numbers:
        return []
    positives = sum(1 for x in numbers if x > 0)
    negatives = sum(x for x in numbers if x < 0)
    return [positives, negatives]
