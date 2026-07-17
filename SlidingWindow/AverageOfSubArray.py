def average_of_subarrays(arr,k):
    if len(arr) < k:
        return "In Sufficient Data"
    
    element_avg = []
    current_sum = sum(arr[:k])
    element_avg.append(current_sum/k)
    
    for i in range(k, len(arr)):
        current_sum += arr[i] - arr[i-k]
        element_avg.append(current_sum/k)        
    
    return element_avg

element_avg = average_of_subarrays([1, 3, 2, 6, -1, 4, 1, 8, 2], 5)
print(element_avg)