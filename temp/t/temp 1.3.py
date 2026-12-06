# c : Power of a Number Using Recursion

# Algorithm
# 1. Start.
# 2. Read the base x.
# 3. Read the exponent n.
# 4. If n == 0, return 1.
# 5. Otherwise, return x * power(x, n-1).
# 6. Display the result.
# 7. Stop.


def power(x, n):
  if n == 0:
     return 1
  else:
     return x * power(x, n - 1)

x = float(input("Enter the base: "))
n = int(input("Enter the exponent: "))

if n < 0:
  print("Please enter a non-negative exponent.")
else:
  print(x, "^", n, "=", power(x, n))