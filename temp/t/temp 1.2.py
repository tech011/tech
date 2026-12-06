# B: Fibonacci Series Using Recursion

# To understand the concept of recursion and implement recursive functions in Python.

# Algorithm
# 1. Start.
# 2. Read the number of terms n.
# 3. Define a recursive function fibonacci(n).
# 4. If n == 0, return 0.
# 5. If n == 1, return 1.
# 6. Otherwise, return fibonacci(n-1) + fibonacci(n-2).
# 7. Call the function for each term from 0 to n-1.
# 8. Display the Fibonacci series.
# 9. Stop.

def fibonacci(n):
  if n == 0:
     return 0
  elif n == 1:
     return 1
  else:
     return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter the number of terms: "))

if n <= 0:
  print("Please enter a positive number.")
else:
  print("Fibonacci Series:")
  for i in range(n):
     print(fibonacci(i), end=" ")