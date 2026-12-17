"""
Write a function to return True if the first and last number of a given list is the same. If the numbers are different, return False.
"""

def list_compare(numbers):
    return True if numbers[0] == numbers[len(numbers)-1] else False

numbers_x = [10, 20, 30, 40, 10]
print(f"Given List {numbers_x} | result is: {list_compare(numbers_x)}")

numbers_y = [75, 65, 35, 75, 30]
print(f"Given List {numbers_y} | result is: {list_compare(numbers_y)}")