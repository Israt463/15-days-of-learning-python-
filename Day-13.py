# Day 13: Dictionaries

## What I learned
Today I learned that a dictionary stores information as key-value pairs. We can use a key to find its value.

Example:

## Python example

```python
student = {
    "name": "Alex",
    "department": "CSE",
    "semester": 4
}

print(student)
print("Name:", student["name"])

student["semester"] = 5
student["cgpa"] = 3.25

print("Updated information:", student)
```

## Practice task
Create a dictionary for a book with its title, author, and publication year. Print each value.
