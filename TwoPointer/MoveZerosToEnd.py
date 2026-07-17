def move_zeros_to_end(numbers):
    if not numbers:
        return[]
    index = 0
    
    for i in range(len(numbers)):
        if numbers[i] != 0:
            numbers[index] = numbers[i]
            index += 1
            
    while index < len(numbers):
        numbers[index] = 0
        index += 1
        
    return numbers

print(move_zeros_to_end([0, 1, 0, 3, 12]))