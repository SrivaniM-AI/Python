def subarray_sum_equals_k(numbers, k):
    currSum = 0
    result = 0
    prefixSums = {0:1}
    
    for num in numbers:
        currSum += num        
        result += prefixSums.get(currSum - k, 0)
        prefixSums[currSum] = prefixSums.get(currSum, 0) + 1
    return result

numbers = []
k = 0
print(subarray_sum_equals_k(numbers, k))

