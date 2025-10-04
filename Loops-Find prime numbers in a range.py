'''
Task 2: Loops - Find Prime Numbers in a Range
**Problem**: Write a Python program that takes a range of numbers (start, end) and prints all prime numbers in that range.

**Example Input**:
```
start = 10
end = 50
```

**Example Output**:
```
Prime numbers between 10 and 50:
11
13
17
19
23
29
31
37
41
43
47
'''

start = int(input())
end = int(input())
print(f"Prime numbers beetween {start} and {end}:")
for number in range(start, end +1):
    if number > 1:
        is_prime = True
        for i in range(2, int(number**0.5) + 1):
            if number % i == 0:
                is_prime = False
        if is_prime:
            print(number)
