# type() Function
# The type() function tells us the data type (class) of an object.
# In Python, everything is an object, and every object has a type.

# 1. Integer (int)
# Whole numbers without decimal points.
print(type(10))       # <class 'int'>
print(type(-10))      # <class 'int'>
print(type(0))        # <class 'int'>


# 2. Floating Point Number (float)
# Numbers that contain decimal points.
print(type(100.5))    # <class 'float'>
print(type(1.53333))  # <class 'float'>
print(type(-144.5))   # <class 'float'>


# 3. String (str)
# A sequence of characters written inside quotes.
print(type("hello world"))  # <class 'str'>
print(type('Mahmoud'))      # <class 'str'>


# 4. List (list)
# An ordered, mutable collection of items.
# Mutable means we can change its contents.
print(type([1, 2, 3, 4, 5]))  # <class 'list'>


# 5. Tuple (tuple)
# An ordered, immutable collection of items.
# Immutable means we cannot change its contents after creation.
print(type((1, 2, 3, 4, 5)))  # <class 'tuple'>


# 6. Dictionary (dict)
# Stores data as key-value pairs.
print(type({"One": 1, "Two": 2, "Three": 3}))  # <class 'dict'>


# 7. Boolean (bool)
# Represents one of two values: True or False.
print(type(2 == 2))  # <class 'bool'>
print(type(True))    # <class 'bool'>
print(type(False))   # <class 'bool'>


# 8. Set (set)
# An unordered collection of unique items.
print(type({1, 2, 3, 4, 5}))  # <class 'set'>


# 9. NoneType
# Represents the absence of a value.
print(type(None))  # <class 'NoneType'>


# 10. Complex (complex)
# Represents complex numbers with real and imaginary parts.
print(type(3 + 5j))  # <class 'complex'>