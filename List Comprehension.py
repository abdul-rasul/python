'''
Write a Python program that takes a list of integers and generates a new list with the square of each number using list comprehension.

**Example Input**:
```
numbers = [1, 2, 3, 4, 5]
```

**Example Output**:
```
[1, 4, 9, 16, 25]
'''
numbers = [1, 2, 3, 4, 5]
square = []
for i in numbers:
    square.append(i**2)
print(square)    
    