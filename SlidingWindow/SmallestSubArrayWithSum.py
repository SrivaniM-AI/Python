import sys

def smallest_subarray_with_given_sum(arr, target):
    if len(arr) < 1:
        return "Insufficient Data"
    
    leftPtr, current, best = 0, 0, sys.maxsize
    for i in range(len(arr)):
        current += arr[i]
        while current >= target:
            best = min(best, i-leftPtr+1)
            current -= arr[leftPtr]
            leftPtr += 1
            
    return 0 if best == sys.maxsize else best
        
min_count = smallest_subarray_with_given_sum([1, 1, 1, 1], 10)
print(min_count)