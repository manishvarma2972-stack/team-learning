print("Hello, Good Morning!")


def average(numbers):
    """Return the average, or 0 for an empty list."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print("Average:", average([]))
