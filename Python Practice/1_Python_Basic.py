"""
Write a Python function that accepts two integer numbers. If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.
"""

def multiplicaiton_or_sum(num1, num2):
    prod = num1 * num2
    if prod <= 1000:
        return prod
    else:
        return num1 + num2

num1, num2 = 10, 20
print(f"The result of {num1} and {num2} is {multiplicaiton_or_sum(num1, num2)}")

num1, num2 = 100, 200
print(f"The result of {num1} and {num2} is {multiplicaiton_or_sum(num1, num2)}")