def remove_duplicates_sorted(numbers):
    if not numbers:
        return 0
    left = 0
    for right in range(1,len(numbers)):
        if numbers[left] != numbers[right]:
            left += 1
            numbers[left] = numbers[right]
    return left + 1

arr = [1,1,2,2,3,4,4]
print(remove_duplicates_sorted(arr))
print(arr)
            