# This is how print works
print("Hello World")
print("my name is mahmoud")

# You can also write multiple statements on the same line using a semicolon
print("Hello World"); print("my name is mahmoud")


# This works because both print statements have the same indentation.
# Python uses indentation to determine which statements belong to the if block.
if True:
    print("this will work")
    print("this will work")


# This causes an IndentationError because the second print statement
# has unexpected indentation. It doesn't match the indentation level
# of the first statement inside the if block.
if True:
        print("syntax error")
         print("syntax error")