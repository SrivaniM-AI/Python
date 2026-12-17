"""
Write a script that takes a list containing duplicate items and returns a new list with only unique elements.
"""

list1 = [1, 2, 2, 3, 4, 4, 4, 5]

#Way 1
list2 = []
for i in list1:
    if i not in list2:
        list2.append(i)
        
print(list2)

#Way 2
list2 = list(set(list1))
print(list2)