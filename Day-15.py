# Day 15: Mini project: student information program

## What I learned
Today I used several topics from the previous days in one small program. This program takes student information, stores it in a dictionary, and displays it.

Concepts used: input, variables, type conversion, dictionaries, and print().

## Python example

```python
print("STUDENT INFORMATION")

name = input("Enter student name: ")
department = input("Enter department: ")
semester = int(input("Enter semester number: "))
cgpa = float(input("Enter CGPA: "))

student = {
    "Name": name,
    "Department": department,
    "Semester": semester,
    "CGPA": cgpa
}

print("\n--- Student Details ---")

for key, value in student.items():
    print(key + ":", value)

print("\nThank you!")
```

## Practice task
Run the program with your own sample information. Then add another field, such as university name.
