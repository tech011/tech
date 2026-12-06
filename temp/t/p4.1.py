# 4 – Queue Using Array and Circular Queue

# A – Simple Queue Using Array
# 1. Aim - Implement a queue using array and perform enqueue, dequeue operations.



# Queue Implementation Using Array

MAX = 5

queue = [None] * MAX

front = -1

rear = -1


# Enqueue operation

def enqueue(value):

  global front, rear

  if rear == MAX - 1:

    print("Queue Overflow")

    return

  if front == -1:

    front = 0

  rear = rear + 1

  queue[rear] = value

  print(value, "inserted into the queue.")


# Dequeue operation

def dequeue():

  global front, rear

  if front == -1 or front > rear:

    print("Queue Underflow")

    return

  value = queue[front]

  print(value, "deleted from the queue.")

  front = front + 1

  # Reset queue when it becomes empty

  if front > rear:

    front = -1

    rear = -1


# Peek operation

def peek():

  if front == -1 or front > rear:

    print("Queue is Empty")

    return

  print("Front element:", queue[front])


# Display operation

def display():

  if front == -1 or front > rear:

    print("Queue is Empty")

    return

  i = front

  print("Queue elements:", end=" ")

  while i <= rear:

    print(queue[i], end=" ")

    i = i + 1

  print()


# Menu-driven program

while True:

  print("\n--- QUEUE MENU ---")

  print("1. Enqueue")

  print("2. Dequeue")

  print("3. Peek")

  print("4. Display")

  print("5. Exit")

  choice = int(input("Enter your choice: "))

  if choice == 1:

    value = int(input("Enter value to insert: "))

    enqueue(value)

  elif choice == 2:

    dequeue()

  elif choice == 3:

    peek()

  elif choice == 4:

    display()

  elif choice == 5:

    print("Program terminated.")

    break

  else:

    print("Invalid choice. Please try again.")








# 2. Theory - Queue is a linear data structure that follows FIFO (First In, First Out) principle.

3. Algorithms – Simple Queue

Algorithm 1: Enqueue(value)
Purpose: Insert an element at the rear of the queue.
1. Start.
2. Check if REAR == MAX - 1.
3. If true, display "Queue Overflow" and go to Step 7.
4. If FRONT == -1, set FRONT = 0.
5. Increment REAR by 1.
6. Store value in QUEUE[REAR].
7. Stop.

Algorithm 2: Dequeue()
Purpose: Remove an element from the front of the queue.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue Underflow" and go to Step 7.
4. Store QUEUE[FRONT] in value.
5. Increment FRONT by 1.
6. Display the deleted element value.
7. Stop.

Algorithm 3: Peek()
Purpose: View the front element without removing it.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue is Empty" and go to Step 6.
4. Display QUEUE[FRONT].
5. Stop.

Algorithm 4: Display()
Purpose: Display all elements from front to rear.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue is Empty" and go to Step 7.
4. Set i = FRONT.
5. Repeat while i