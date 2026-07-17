def longest_subarray_with_sum_less_than_or_equal_k(numbers, target):
    if len(numbers) < 1:
        return "In Sufficient Data"
    
    left, current_sum, best = 0, 0 , 0
    for i in range(len(numbers)):
        current_sum += numbers[i]
        while current_sum > target:            
            current_sum -= numbers[left]            
            left +=1          
        best = max(best, i-left+1)
    return best

best = longest_subarray_with_sum_less_than_or_equal_k([4], 4)
print(best)
        