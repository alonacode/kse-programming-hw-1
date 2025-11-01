def calculate_stats(numbers):
    """
    Calculate min, max, and average from a list of numbers.
    Returns: dictionary with keys 'min', 'max', 'average'
    """
    return {
        'min': min(numbers),
        'max': max(numbers),
        'average': sum(numbers) / len(numbers)
    }


result = calculate_stats([10, 20, 30, 40, 50])
print(result)