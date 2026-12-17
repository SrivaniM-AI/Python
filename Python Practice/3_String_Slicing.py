"""
Display only those characters which are present at an even index number in given string.
"""

st = "Python Programming"
print("Printing only even index chars")

for i in range(len(st)):
    if i % 2 == 0:
        print(st[i])