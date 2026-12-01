# Day 3: User input and type conversion

## What I learned
Today I learned how to take information from a user with `input()`. Input is received as text, so `int()` or `float()` can convert it into a number when needed.

Example:

## Python example

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello,", name)
print("Next year you will be", age + 1)
```

## Practice task
Ask the user for two numbers and print their sum. Convert both inputs to integers first.
