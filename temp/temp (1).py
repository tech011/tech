# 1: Linear Algorithms

# Aim: 
# To implement linear algorithms in Python for (i) searching an element in a list using Linear Search, (ii) finding 
# the largest number in a list and (iii) finding the sum of all elements of a list, and to analyse their time complexity. 


def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


def find_largest(arr):
    largest = arr[0]
    for x in arr[1:]:
        if x > largest:
            largest = x
    return largest


def find_sum(arr):
    total = 0
    for x in arr:
        total += x
    return total


data = [34, 7, 23, 32, 5, 62, 14]

print("List:", data)

key = 23
pos = linear_search(data, key)

if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

key = 50
pos = linear_search(data, key)

if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

print("Largest element:", find_largest(data))
print("Sum of elements:", find_sum(data))