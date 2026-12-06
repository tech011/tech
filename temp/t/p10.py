# 10 – Bubble Sort, Quick Sort and Merge Sort 
# 1. Aim - To implement Bubble Sort, Quick Sort, and Merge Sort algorithms in Python to arrange a 
# list of elements in ascending order.



# Bubble Sort
def bubble_sort(arr):
  n = len(arr)
  for i in range(n - 1):
     swapped = False
     for j in range(n - i - 1):
       if arr[j] > arr[j + 1]:
          arr[j], arr[j + 1] = arr[j + 1], arr[j]
          swapped = True
     if not swapped:
       break
  return arr


# Quick Sort
def quick_sort(arr):
  if len(arr) <= 1:
     return arr

  pivot = arr[-1]
  left = []
  right = []

  for i in range(len(arr) - 1):
     if arr[i] <= pivot:
        left.append(arr[i])
     else:
        right.append(arr[i])

  return quick_sort(left) + [pivot] + quick_sort(right)


# Merge Sort
def merge_sort(arr):
  if len(arr) <= 1:
     return arr

  mid = len(arr) // 2
  left = merge_sort(arr[:mid])
  right = merge_sort(arr[mid:])

  return merge(left, right)


def merge(left, right):
  result = []
  i = 0
  j = 0

  while i < len(left) and j < len(right):
     if left[i] <= right[j]:
        result.append(left[i])
        i += 1
     else:
        result.append(right[j])
        j += 1

  while i < len(left):
    result.append(left[i])
    i += 1

  while j < len(right):
    result.append(right[j])
    j += 1

  return result


# Main Program
while True:
  print("\n--- SORTING ALGORITHMS ---")
  print("1. Bubble Sort")
  print("2. Quick Sort")
  print("3. Merge Sort")
  print("4. Exit")

  choice = int(input("Enter your choice: "))

  if choice == 4:
    print("Program terminated.")
    break

  if choice in [1, 2, 3]:
    n = int(input("Enter number of elements: "))
    arr = list(map(int, input("Enter elements: ").split()))

    if len(arr) != n:
       print("Please enter exactly", n, "elements.")
       continue

    if choice == 1:
          print("Sorted Array using Bubble Sort:",
             bubble_sort(arr.copy()))

    elif choice == 2:
          print("Sorted Array using Quick Sort:",
             quick_sort(arr.copy()))

    elif choice == 3:
          print("Sorted Array using Merge Sort:",
             merge_sort(arr.copy()))

  else:
    print("Invalid choice!")









Algorithm 1: Bubble Sort
1. Start.
2. Accept the number of elements and store them in an array.
3. Repeat the following steps for n-1 passes:
   - Compare each pair of adjacent elements.
   - If the current element is greater than the next element, swap them.
   - Continue until the end of the unsorted portion of the array.
4. Repeat until all elements are sorted or no swapping occurs in a pass.
5. Display the sorted array.
6. Stop.

Algorithm 2: Quick Sort
1. Start.
2. Accept the number of elements and store them in an array.
3. Select the last element as the pivot.
4. Partition the array:
   - Place all elements smaller than or equal to the pivot on its left side.
   - Place all elements greater than the pivot on its right side.
   - Place the pivot in its correct sorted position.
5. Recursively apply Quick Sort to the left subarray.
6. Recursively apply Quick Sort to the right subarray.
7. Display the sorted array.
8. Stop.

Algorithm 3: Merge Sort
1. Start.
2. Accept the number of elements and store them in an array.
3. If the array contains zero or one element, return the array.
4. Divide the array into two halves.
5. Recursively apply Merge Sort to the left half.
6. Recursively apply Merge Sort to the right half.
7. Merge the two sorted halves:
   - Compare the first elements of both halves.
   - Copy the smaller element into the resultant array.
   - Repeat until all elements from both halves are merged.
   - Copy any remaining elements.
8. Display the sorted array.
9. Stop.