def sum_even_numbers(start, end):
    """
    Calculate sum of all even numbers from start to end (inclusive).
    Use a loop and if statement.
    """
    total = 0
    for x in range(start, end + 1):
        if x % 2 == 0:
            total += x
    return total


print(sum_even_numbers(1, 10))
print(sum_even_numbers(5, 15))