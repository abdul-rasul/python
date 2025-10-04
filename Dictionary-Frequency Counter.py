'''
Write a Python program that counts the frequency of each word in a given string. The program should ignore case and punctuation.

**Example Input**:
```
text = "Hello world! Hello everyone. Welcome to the world of Python."
```

**Example Output**:
```
{'hello': 2, 'world': 2, 'everyone': 1, 'welcome': 1, 'to': 1, 'the': 1, 'of': 1, 'python': 1}
'''
text = "Hello world! Hello everyone. Welcome to the world of Python."
text = text.lower()
isare = "!,:;.?"
for i in isare:
    text = text.replace(i,"")

words = text.split()
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print(frequency)           
