def peak_element(numbers):
    low = 0
    high = len(numbers) - 1
    while low < high:
        mid = (low + high) // 2
        if numbers[mid] < numbers[mid+1]:
            low = mid + 1
        else:
            high = mid
    return low

print(peak_element([1,2,3,4,5,6]))