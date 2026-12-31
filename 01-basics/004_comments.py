# Comments in Python
# A comment starts with the # symbol.
# Python ignores comments when executing the code.

# Common uses of comments:
# 1. Provide information about the file.
# 2. Mention who created or maintains the file.
# 3. Record when the file was created or last updated.
# 4. Explain why the file or a specific piece of code exists.
# 5. Explain code before a line or beside it (inline comment).
# 6. Temporarily prevent a line of code from running.

# Example 1: A comment on its own line
# This line prints a greeting.
print("Hello World")

# Example 2: An inline comment
print(True)  # This is an inline comment.

# Example 3: Commenting out code
# print(False)  # Python will ignore this line.

# Example 4: Comments before a line of code
# Print the user's name.
print("Mahmoud")

# Example 5: File information
# File: main.py
# Created by: Mahmoud
# Created on: 31-12-2026
# Purpose: how comments work in Python.

# Multiline string (Docstring)
"""
    This is a multiline string.
    It allows you to write text across multiple lines.
"""

# Example 1: File documentation

"""
    File: main.py
    Created by: Mahmoud
    Created on: 31-12-2026
    Purpose: Explain how Python comments and docstrings work.
"""

# Example 2: Function documentation

def say_hello():
    """
    This function prints a greeting.
    It takes no arguments and returns nothing.
    """
    print("Hello World")    
