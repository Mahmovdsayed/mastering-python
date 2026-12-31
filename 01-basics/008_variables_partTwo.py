# Python Variables - Part 2

# 1. Source Code
# Source code is the original code written by a programmer.
# Example: x = 10

# 2. Translation
# Translation is the process of converting source code
# into another form that a computer can execute.

# 3. Compilation
# Compilation is the process of translating source code
# into another representation before execution.
# A compiler may translate code into machine code or bytecode.

# 4. Run Time
# Runtime is the period when a program is actually executing.

# 5. Interpretation
# Interpretation is the process of executing code
# through an interpreter, often translating instructions as needed.

# 6. Dynamic Typing
# Python is a dynamically typed language.
# This means you don't need to declare a variable's type.
# A variable can reference objects of different types during execution.

x = 10
print(x)       # 10

x = "hello"
print(x)       # hello

# The same variable now references a string instead of an integer.
print(type(x))  # <class 'str'>

# 7. Reserved Keywords
# Python has reserved words with special meanings.
# You cannot use them as variable names, function names, or class names.

# Examples of reserved keywords:
# if, else, elif, def, class, for, while, return, import

# Use help("keywords") to display Python's reserved keywords.
help("keywords")

# Incorrect:
# if = 10
# class = "Python"
# def = "Hello"

# Correct:
my_if = 10
my_class = "Python"
my_def = "Hello"

# 8. Multiple Variable Assignment
# You can assign multiple values to multiple variables in one line.

a, b, c = 1, 2, 3

print(a)  # 1
print(b)  # 2
print(c)  # 3

# 9. Unpacking Errors
# The number of variables must match the number of values.

# Incorrect: 3 variables but only 2 values.
# a, b, c = 1, 2
# ValueError: not enough values to unpack (expected 3, got 2)

# Incorrect: 3 variables but 4 values.
# a, b, c = 1, 2, 3, 4
# ValueError: too many values to unpack (expected 3)

# 10. Assigning the Same Value to Multiple Variables
# You can assign one value to multiple variables.

x = y = z = 100

print(x)  # 100
print(y)  # 100
print(z)  # 100
