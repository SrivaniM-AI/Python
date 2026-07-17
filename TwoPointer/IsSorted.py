def is_sorted(numbers):
    
    for right in range(1, len(numbers)):
        if numbers[right-1] > numbers[right]:
            return False
    return True

print(is_sorted([1,2,3,4]))
        