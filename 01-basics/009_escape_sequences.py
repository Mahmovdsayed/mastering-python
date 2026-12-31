# Python - Escape Sequences Characters

# Escape sequences are special characters that start with a backslash (\).
# They are used to represent special characters inside strings.

# 1. \b => Backspace
# Moves the cursor one position backward.
# In many terminals, it visually removes the previous character.

print("hello\bworld")

# 2. Backslash + Newline => Line Continuation
# A backslash at the end of a physical line tells Python
# that the statement continues on the next line.
# It does NOT insert a new line in the output.

print("hello \
i love \
python")

# 3. \\ => Escape Backslash
# Use two backslashes to print one literal backslash.

print("I love backslash: \\")

# 4. \' => Escape Single Quote
# Allows you to use a single quote inside a single-quoted string.

print('I love single quote \'true\'')

# 5. \" => Escape Double Quote
# Allows you to use a double quote inside a double-quoted string.

print("I love double quote \"true\"")

# 6. \n => Line Feed (New Line)
# Moves the text to a new line.

print("hello world\nnew line")

# 7. \r => Carriage Return
# Moves the cursor to the beginning of the current line.
# Following characters may overwrite the existing text.

print("123456\rABCD")

# 8. \t => Horizontal Tab
# Adds a horizontal tab (spacing).

print("hello\tworld")

# 9. \xhh => Hexadecimal Character
# Represents a character using a two-digit hexadecimal value.
# Example: 4F in hexadecimal represents the letter O.

print("\x4F")  # O

# 10. \ooo => Octal Character
# Represents a character using up to three octal digits.

print("\101")  # A

# 11. \uXXXX => Unicode Character
# Represents a Unicode character using four hexadecimal digits.

print("\u0041")  # A

# 12. \UXXXXXXXX => Unicode Character
# Represents a Unicode character using eight hexadecimal digits.

print("\U0001F600")  # 😀