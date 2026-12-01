# Day 12: Sets

## What I learned
Today I learned that a set stores unique values. Duplicate values are removed automatically. Sets are useful when we want to work with distinct items.

Example:

## Python example

```python
numbers = {1, 2, 2, 3, 4, 4}

print(numbers)  # Duplicate values appear only once.

numbers.add(5)
print("After adding:", numbers)

numbers.discard(2)
print("After removing:", numbers)
```

## Practice task
Create a set with repeated numbers. Print it, add a new number, and remove one number.
