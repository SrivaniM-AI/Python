"""
Print the following pattern where each row contains a number repeated a specific number of times based on its value.
"""

rows = 5

""" for i in range(1, rows+1):
    print(str(i) * i) """
    
    
for i in range(1, rows+1):
    for j in range(0, i):
        print(i, end = " ")
    print("")