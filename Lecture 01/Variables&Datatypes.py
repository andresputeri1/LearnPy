
# ==================================================
# LECTURE 01: VARIABLES AND DATA TYPES
# ==================================================

# 1. VARIABLES
# A variable is a name that refers to a value.
# Python automatically determines the type of a value.

x = 10
y = 3.14
name = "Andres"

print(x, y, name)

# Reassignment
x = 20
print(x)

# Multiple assignment
a, b, c = 1, 2, 3

# Naming conventions: snake_case for variables,
# uppercase for constants.
student_age = 20
PI = 3.14159

# 2. DATA TYPES

a = 10             # int: integer
b = 3.14           # float: floating-point number
c = 2 + 3j         # complex: complex number
d = "Mathematics"  # str: string
e = True           # bool: Boolean
f = None           # NoneType: absence of a value

# Checking data types
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))

# Real and imaginary components
print(c.real)
print(c.imag)

# 3. TYPE CONVERSION

print(float(10))      # 10.0
print(int(3.99))      # 3 (truncation, not rounding)
print(int("123"))     # 123
print(str(100))       # "100"
print(complex(2, 3))  # (2+3j)
print(bool(0))        # False
print(bool(1))        # True

# 4. ARITHMETIC OPERATORS

x, y = 10, 3

print(x + y)   # Addition
print(x - y)   # Subtraction
print(x * y)   # Multiplication
print(x / y)   # Division
print(x // y)  # Floor division
print(x % y)   # Modulus (remainder)
print(x ** y)  # Exponentiation

# Assignment operators
x += 2         # Equivalent to x = x + 2
x -= 2
x *= 2
x /= 2

# 5. COMPARISON AND LOGICAL OPERATORS

x, y = 10, 5

print(x == y)  # Equal to
print(x != y)  # Not equal to
print(x > y)   # Greater than
print(x < y)   # Less than
print(x >= y)  # Greater than or equal to
print(x <= y)  # Less than or equal to

print(x > 0 and y > 0)
print(x > 0 or y < 0)
print(not x == y)

# 6. STRINGS

s = "Mathematics"

print(s[0])       # First character
print(s[-1])      # Last character
print(s[0:4])     # Slicing: Math
print(len(s))     # Length
print(s.upper())  # Uppercase
print(s.lower())  # Lowercase

# Concatenation and repetition
print("Pure" + " Mathematics")
print("Python " * 3)

# Formatted strings (f-strings)
name = "Andres"
age = 20
print(f"My name is {name} and I am {age} years old.")

# 7. USER INPUT
# input() always returns a string.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"{name} is {age} years old.")

# 8. COLLECTIONS (INTRODUCTION)

a = [1, 2, 3]           # list: ordered, mutable
b = (1, 2, 3)           # tuple: ordered, immutable
c = {1, 2, 3}           # set: unique elements
d = {"x": 1, "y": 2}    # dict: key-value pairs

# 9. PRACTICE EXERCISES

# Exercise 1: Declare a variable of each basic data type
# and print its value and type.

# Exercise 2: Calculate the area and circumference
# of a circle with radius 5.

# Exercise 3: Convert 25 degrees Celsius to Fahrenheit.

# Exercise 4: Given z = 3 + 4j, calculate its modulus
# using abs() and verify the result mathematically.

# Exercise 5: Ask the user for two numbers and print
# their sum, product and quotient.

# ================= END OF LECTURE =================
