# 2 – Array Operations and Stack Implementation Using Array

# A – Array Operations
# 1. Aim
# Array operations and Stack implementation using Array.



arr = [10, 20, 30, 40, 50]

while True:
    print("\n===== ARRAY OPERATIONS =====")
    print("1. Traversal")
    print("2. Insertion")
    print("3. Deletion")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            # Traversal
            print("Array elements:")

            for i in range(len(arr)):
                print(arr[i], end=" ")
            print()

        case 2:
            # Insertion
            element = int(input("Enter element to insert: "))
            position = int(input("Enter position: "))

            if position < 0 or position > len(arr):
                print("Invalid position")
            else:
                # Add extra space
                arr.append(0)

                # Shift elements to the right
                for i in range(len(arr) - 1, position, -1):
                    arr[i] = arr[i - 1]

                # Insert new element
                arr[position] = element

            print("Element inserted successfully.")

        case 3:
            # Deletion
            position = int(input("Enter position to delete: "))

            if position < 0 or position >= len(arr):
                print("Invalid position")
            else:
                # Shift elements to the left
                for i in range(position, len(arr) - 1):
                    arr[i] = arr[i + 1]

                # Remove the last element manually
                arr = arr[:len(arr) - 1]
                print("Element deleted successfully.")

        case 4:
            # Display
            print("Array:", arr)

        case 5:
            print("Program terminated.")
            break

        case _:
            print("Invalid choice.")





# 2. Theory
# An array is a collection of elements stored in a single variable. Each element is accessed using an index.

Algorithm 1: Array Traversal
1. Start.
2. Read the array arr.
3. Repeat for i = 0 to len(arr) - 1.
4. Display arr[i].
5. Stop.

Algorithm 2: Array Insertion
1. Start.
2. Read the element to be inserted.
3. Read the position where the element is to be inserted.
4. Check whether the position is valid (0 ≤ position ≤ len(arr)).
5. If the position is invalid, display "Invalid position" and stop the insertion operation.
6. Add one extra space to the array.
7. Shift all elements from the last position up to the insertion position one position to the right.
8. Insert the new element at the given position.
9. Display "Element inserted successfully."
10. Stop.

Algorithm 3: Array Deletion
1. Start.
2. Read the position of the element to be deleted.
3. Check whether the position is valid (0 ≤ position < len(arr)).
4. If the position is invalid, display "Invalid position" and stop the deletion operation.
5. Shift all elements after the given position one position to the left.
6. Remove the last element from the array.
7. Display "Element deleted successfully."
8. Stop.

Algorithm 4: Array Display
1. Start.
2. Read the array arr.
3. Traverse the array from the first element to the last element.
4. Display each element of the array.
5. Stop.