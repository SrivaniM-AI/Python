def searh_insert_position(numbers, target):
    low = 0
    high = len(numbers) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return low

numbers = [1, 3, 4, 4, 4, 4]
element = 4
indx = searh_insert_position(numbers, element)
numbers.insert(indx, element)
print(numbers)

        