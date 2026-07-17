def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1
    
    while low <= high:
        mid = low + (high - low) // 2
        
        if numbers[mid] == target:
            return mid
        
        if numbers[mid] < target:
            low = mid + 1
            
        else:
            high = mid - 1
    return -1

print(binary_search([1, 3, 5, 7, 9], 7))
        
            