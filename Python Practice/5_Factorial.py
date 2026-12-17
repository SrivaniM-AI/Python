"""
Write a program that calculates the factorial of a given number (e.g., 5!)
"""

def calculate_factorial(num):
    if num == 0:
        return 1
    return num * calculate_factorial(num - 1)

print(calculate_factorial(5))

# with for loop
fac = 1
num = 5
for i in range(1, num + 1):
    fac = fac * i
    
print(f"Factorial of {num} is {fac}")