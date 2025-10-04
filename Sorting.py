'''
Task 15: Sorting - Sort Words by Length
**Problem**: Write a Python program that sorts a list of words by their length (from shortest to longest).

**Example Input**:
```python
words = ["apple", "banana", "pear", "grape"]
```

**Example Output**:
```
['pear', 'grape', 'apple', 'banana']
'''
words = ["apple", "banana", "pear", "grape"]
sorted_words = sorted(words, key=len)
print(sorted_words)