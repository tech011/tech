# 4 – Queue Using Array and Circular Queue
# B – Circular Queue Using Array 
# 1. Aim - Implement a queue using array and perform enqueue, dequeue operations.


# Circular Queue Using Array

MAX = 5

queue = [None] * MAX

front = -1

rear = -1


# Enqueue operation

def enqueue(value):

  global front, rear

  # Check queue overflow

  if (rear + 1) % MAX == front:

    print("Queue Overflow")

    return

  # Insert the first element

  if front == -1:

    front = 0

    rear = 0

  else:

    rear = (rear + 1) % MAX

  queue[rear] = value

  print(value, "inserted into the queue.")


# Dequeue operation

def dequeue():

  global front, rear

  # Check queue underflow

  if front == -1:

    print("Queue Underflow")

    return

  value = queue[front]

  print(value, "deleted from the queue.")

  # If only one element exists

  if front == rear:

    front = -1

    rear = -1

  else:

    front = (front + 1) % MAX


# Peek operation

def peek():

  if front == -1:

    print("Queue is Empty")

  else:

    print("Front element:", queue[front])


# Display operation

def display():

  if front == -1:

    print("Queue is Empty")

    return

  print("Queue elements:", end=" ")

  i = front

  while True:

    print(queue[i], end=" ")

    if i == rear:

      break

    i = (i + 1) % MAX

  print()


# Menu-driven program

while True:

  print("\n--- CIRCULAR QUEUE MENU ---")

  print("1. Enqueue")

  print("2. Dequeue")

  print("3. Peek")

  print("4. Display")

  print("5. Exit")

  choice = input("Enter your choice: ")

  if choice == "1":

    value = int(input("Enter value to insert: "))

    enqueue(value)

  elif choice == "2":

    dequeue()

  elif choice == "3":

    peek()

  elif choice == "4":

    display()

  elif choice == "5":

    print("Program terminated.")

    break

  else:

    print("Invalid choice. Please try again.")





# 1. Theory - Circular Queue is a linear data structure in which the last position is connected to the first position.
# It follows FIFO (First In, First Out).


2. Algorithms – Circular Queue

Algorithm 1: Enqueue(value)
Purpose: Insert an element into the circular queue.
1. Start.
2. If (REAR + 1) % MAX == FRONT, display "Queue Overflow" and stop.
3. If FRONT == -1, set FRONT = 0 and REAR = 0.
4. Otherwise, set REAR = (REAR + 1) % MAX.
5. Set QUEUE[REAR] = VALUE.
6. Stop.

Algorithm 2: Dequeue()
Purpose: Remove the front element from the circular queue.
1. Start.
2. If FRONT == -1, display "Queue Underflow" and stop.
3. Store QUEUE[FRONT] in VALUE.
4. If FRONT == REAR, set FRONT = -1 and REAR = -1.
5. Otherwise, set FRONT = (FRONT + 1) % MAX.
6. Display the deleted value.
7. Stop.

Algorithm 3: Peek()
Purpose: Display the front element without removing it.
1. Start.
2. If FRONT == -1, display "Queue is Empty" and stop.
3. Display QUEUE[FRONT].
4. Stop.

Algorithm 4: Display()
Purpose: Display all elements from front to rear, including circular wrap-around.
1. Start.
2. If FRONT == -1, display "Queue is Empty" and stop.
3. Set i = FRONT.
4. Repeat:
   - Display QUEUE[i].
   - If i == REAR, exit the loop.
   - Set i = (i + 1) % MAX.
5. Stop.




