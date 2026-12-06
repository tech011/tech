# B – Stack Implementation Using Array

# 1. Aim
# Array operations and Stack implementation using Array.



# Stack Implementation using Array (Python List)

MAX = 5
stack = [None] * MAX
top = -1

# Function for PUSH operation
def push(stack, top, max_size, item):
    if top == max_size - 1:
        print("Stack Overflow")
    else:
        top = top + 1
        stack[top] = item
        print("Element inserted successfully")
    return top


# Function for POP operation
def pop(stack, top):
    if top == -1:
        print("Stack Underflow")
    else:
        item = stack[top]
        stack[top] = None
        top = top - 1
        print("Deleted element:", item)
    return top


# Function for PEEK operation
def peek(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Top element:", stack[top])


# Function for DISPLAY operation
def display(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Stack elements:")
        i = top
        while i >= 0:
            print(stack[i])
            i = i - 1


# Main program
while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            item = int(input("Enter element to insert: "))
            top = push(stack, top, MAX, item)

        case 2:
            top = pop(stack, top)

        case 3:
            peek(stack, top)

        case 4:
            display(stack, top)

        case 5:
            print("Program terminated.")
            break

        case _:
            print("Invalid choice! Please try again.")







# theory
# Stack is a linear data structure in which insertion and deletion are performed from one end called TOP.
# Stack follows LIFO (Last In, First Out) principle.


Algorithm 1: PUSH
Purpose: Insert an element into the stack.

Algorithm PUSH(STACK, TOP, MAX, ITEM)
1. Start.
2. Check if TOP == MAX - 1.
3. If yes, display "Stack Overflow" and go to Step 7.
4. Otherwise, increment TOP by 1.
5. Set STACK[TOP] = ITEM.
6. Display "Element inserted successfully".
7. Stop.
Algorithm 2: POP
Purpose: Remove the top element from the stack.

Algorithm POP(STACK, TOP)
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack Underflow" and go to Step 7.
4. Store STACK[TOP] in ITEM.
5. Decrement TOP by 1.
6. Display the deleted element ITEM.
7. Stop.
Algorithm 3: PEEK
Purpose: View the top element without removing it.

Algorithm PEEK(STACK, TOP)
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack is empty" and go to Step 6.
4. Display STACK[TOP] as the top element.
5. Do not modify TOP.
6. Stop.
Algorithm 4: DISPLAY
Purpose: Display all elements of the stack.

Algorithm DISPLAY(STACK, TOP)
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack is empty" and go to Step 7.
4. Set i = TOP.
5. Repeat while i >= 0:
   - Display STACK[i].
   - Decrement i by 1.
6. Continue until i < 0.
7. Stop.