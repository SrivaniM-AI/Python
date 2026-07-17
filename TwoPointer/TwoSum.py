def two_sum_sorted(numbers, target):
    right = len(numbers)-1
    left = 0
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
            
print(two_sum_sorted([1, 2, 3, 4, 6], 6))