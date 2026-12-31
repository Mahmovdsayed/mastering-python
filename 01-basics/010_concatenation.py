# Concatenation
# Concatenation means combining two or more strings together.
# In Python, we use the + operator to concatenate strings.

# 1. Basic Concatenation

msg = "I love"
lang = "Python"

print(msg + " " + lang)  # I love Python


# 2. Store Concatenated Strings in a Variable

full = msg + " " + lang

print(full)  # I love Python


# 3. Concatenating Multiple Strings

first = "Hello"
second = "World"
third = "Python"

result = first + " " + second + " " + third

print(result)  # Hello World Python


# 4. Multiline Strings Using Line Continuation
# A backslash (\) continues the string on the next physical line.
# It does not add a new line to the actual string.

a = "first \
second \
third"

b = "a \
b \
c"

print(a)  # first second third
print(b)  # a b c


# 5. Concatenation with New Lines
# Use \n to insert a new line between strings.

print(a + "\n" + b)


# 6. Concatenation TypeError
# You cannot directly concatenate a string with an integer.
# Both operands must be strings.

# Incorrect:
# print("hello" + 1)
# TypeError: can only concatenate str (not "int") to str


# 7. Concatenation Using Variables

name = "Mahmoud"
job = "Developer"

info = "My name is " + name + " and I am a " + job

print(info)