def binary_search_first_occurence(numbers, target):
    low = 0
    high = len(numbers) - 1
    result = -1
    
    while low <= high:
        mid = (low + high) // 2
        
        if numbers[mid] == target:
            result = mid
            high = mid - 1
            
        elif numbers[mid] < target:
            low = mid + 1
            
        else:
            high = mid - 1
            
    return result

print(binary_search_first_occurence([1, 2, 2, 2, 3, 4],2))
        