# 3: Binary Search, Merge Sort and Quick Sort
# (Divide and Conquer)

# Aim: 
# To implement Binary Search, Merge Sort and Quick Sort in Python using the Divide and Conquer strategy and 
# to compare their time complexities.



# ---------- Binary Search ----------

def binary_search(arr, low, high, key):
    """Recursive binary search on a sorted list."""

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)

    else:
        return binary_search(arr, mid + 1, high, key)


# ---------- Merge Sort ----------

def merge_sort(arr):
    """Sort arr using merge sort and return sorted list."""

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ---------- Quick Sort ----------

def partition(arr, low, high):
    """Lomuto partition using last element as pivot."""

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):

    if low < high:
        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


# ---------- Main Program ----------

data = [38, 27, 43, 3, 9, 82, 10]

print("Original list    :", data)

sorted_ms = merge_sort(data)

print("After Merge Sort :", sorted_ms)

qs = data[:]

quick_sort(qs, 0, len(qs) - 1)

print("After Quick Sort :", qs)


# Binary Search: Element Present
key = 43

idx = binary_search(
    sorted_ms, 0, len(sorted_ms) - 1, key
)

print(
    f"Binary Search: {key} found at index {idx}"
    if idx != -1
    else f"Binary Search: {key} not found"
)


# Binary Search: Element Absent
key = 15

idx = binary_search(
    sorted_ms, 0, len(sorted_ms) - 1, key
)

print(
    f"Binary Search: {key} found at index {idx}"
    if idx != -1
    else f"Binary Search: {key} not found"
)