# A - Recursion

# 1. Aim
# To understand the concept of recursion and implement recursive functions in Python.

# Algorithm
# 1. Start.
# 2. Read an integer n.
# 3. If n == 0 or n == 1, return 1.
# 4. Otherwise, return n * factorial(n-1).
# 5. Display the factorial.
# 6. Stop.


def factorial(n):
  if n == 0 or n == 1:
     return 1
  else:
     return n * factorial(n - 1)

n = int(input("Enter a number: "))

if n < 0:
  print("Factorial is not defined for negative numbers.")
else:
  print("Factorial of", n, "is:", factorial(n))
