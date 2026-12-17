"""
Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.
"""

sentence = "Learning Python is fun!"

counter = 0
for ch in sentence.lower():
    if ch in 'aeiou':
        counter += 1
        
print(f"frequency of vowels in the given sentence \"{sentence}\" is: {counter}")
