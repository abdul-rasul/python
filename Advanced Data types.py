'''
Task 1: Advanced Data Types - List and Dictionary Manipulation
**Problem**: Write a Python program that takes a list of dictionaries where each dictionary contains information about a person (`name`, `age`, and `city`). The program should:

1. Print the names of all people who are older than 25.
2. Sort the list by `age` in descending order and print the sorted list.

**Example Input**:
```python
people = [
    {'name': 'Alice', 'age': 30, 'city': 'New York'},
    {'name': 'Bob', 'age': 22, 'city': 'San Francisco'},
    {'name': 'Charlie', 'age': 35, 'city': 'Los Angeles'}
]
```

**Example Output**:
```
Names of people older than 25:
Alice
Charlie

Sorted by age (descending):
[{'name': 'Charlie', 'age': 35, 'city': 'Los Angeles'},
 {'name': 'Alice', 'age': 30, 'city': 'New York'},
 {'name': 'Bob', 'age': 22, 'city': 'San Francisco'}]
```
'''
people = [
    {'name': 'Alice', 'age': 30, 'city': 'New York'},
    {'name': 'Bob', 'age': 22, 'city': 'San Francisco'},
    {'name': 'Charlie', 'age': 35, 'city': 'Los Angeles'}
]

print("Names of people older than 25: ")
for person in people:
    if person['age'] > 25:
      print(person ['name'])

sorted_people = sorted(people, key=lambda p: p['age'], reverse=True)
print('Sorted by age (descending)')  
for person in sorted_people:  
    print(sorted_people)