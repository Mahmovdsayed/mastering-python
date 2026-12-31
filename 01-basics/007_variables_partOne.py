# Python Variables - Part 1

# A variable is a name used to store or reference a value in memory.
# We create a variable by giving it a name and assigning it a value.

firstVariable = "my first var"
print(firstVariable)

# 1. Variable naming rules

# Variable names can start with:
# - Letters (A-Z, a-z)
# - Underscore (_)

name = "Mahmoud"
Name = "Ahmed"
_name = "Mohamed"
first_name = "Ali"

# 2. Variable names cannot start with:
# - Numbers (0-9)
# - Special characters (such as @, #, $, %)

# Incorrect examples:
# 1name = "Mahmoud"   # SyntaxError
# @name = "Mahmoud"   # SyntaxError

# 3. Numbers are allowed inside or at the end of variable names.

my100_var = "Hello"
user2 = "Ahmed"
number_10 = 100

print(my100_var)
print(user2)
print(number_10)

# 4. Python is case-sensitive.
# This means uppercase and lowercase letters are different.

name = "Mahmoud"
Name = "Ahmed"

print(name)  # Mahmoud
print(Name)  # Ahmed

# 5. Variable names cannot contain spaces.
# Use underscores instead.

first_name = "Mahmoud"

# Incorrect:
# first name = "Mahmoud"  # SyntaxError

# 6. Python reserved keywords cannot be used as variable names.

# Incorrect:
# if = 10
# class = "Python"

# Correct:
my_if = 10
my_class = "Python"

# 7. Variables must be defined before they are used.

# Incorrect:
# print(mahmoud)
# mahmoud = "mo"

# This causes a NameError because Python executes code from top to bottom.
# When Python reaches print(mahmoud), the variable doesn't exist yet.

# Correct:
mahmoud = "mo"
print(mahmoud)  # mo

# Python executes statements sequentially (from top to bottom).

# Python follows a naming convention called snake_case.

# Recommended
first_name = "Mahmoud"
user_age = 25
total_price = 100

# Valid, but not recommended for ordinary variables
firstName = "Mahmoud"
UserAge = 25