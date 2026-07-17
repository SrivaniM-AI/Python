def build_prefix_sum(numbers):    
    prefix_sum = [0] * len(numbers)
    prefix_sum[0] = numbers[0]    
    
    for i in range(1, len(numbers)):
        prefix_sum[i] = numbers[i] + prefix_sum[i-1]
    return prefix_sum

def range_sum(prefix, left, right):
    if left == 0:
        return prefix[right]
    return prefix[right]-prefix[left-1]
    
numbers = [2, 1, 3, 4, 5]

prefix = build_prefix_sum(numbers)
print(prefix)
print(range_sum(prefix, 1, 3))  # 8
print(range_sum(prefix, 0, 2))  # 6
print(range_sum(prefix, 2, 4))  # 12