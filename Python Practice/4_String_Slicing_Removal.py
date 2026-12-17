"""
Write a function to remove characters from a string starting from index 0 up to n and return a new string.
"""

def remove_chars(st,n):
    return st[n:]

print(remove_chars("Python Programming is Awesome", 3))
print(remove_chars("Python Programming is Awesome", 6))