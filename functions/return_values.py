def min_max(numbers):
    return min(numbers), max(numbers)
nums = [4, 8, 1, 9]
minimum, maximum = min_max(nums)
print("Min:", minimum)
print("Max:", maximum)