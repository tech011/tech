# 7 – Min Heap and Priority Queue for Task Scheduling
# Aim - To implement a Min Heap in Python and use it to build a Priority Queue for a task-scheduling scenario, 
# where tasks with higher priority are executed before tasks with lower priority.


# Min Heap and Priority Queue for Task Scheduling

class MinHeap:

     def __init__(self):

           self.heap = []


     # Insert an element into the Min Heap

     def insert(self, item):

        self.heap.append(item)

        i = len(self.heap) - 1

        # Heapify-up

        while i > 0:

            parent = (i - 1) // 2

            if self.heap[parent] <= self.heap[i]:

                break

            self.heap[parent], self.heap[i] = (

                self.heap[i], self.heap[parent]

            )

            i = parent


     # Remove and return the minimum element

     def delete_min(self):

        if len(self.heap) == 0:

            return None

        minimum = self.heap[0]

        last = self.heap.pop()

        if len(self.heap) > 0:

            self.heap[0] = last

            self.heapify_down(0)

        return minimum


     # Restore Min Heap property downward

     def heapify_down(self, i):

        size = len(self.heap)

        while True:

            smallest = i

            left = 2 * i + 1

            right = 2 * i + 2

            if (left < size and

                      self.heap[left] < self.heap[smallest]):

                smallest = left

            if (right < size and

                      self.heap[right] < self.heap[smallest]):

                smallest = right

            if smallest == i:

                break

            self.heap[i], self.heap[smallest] = (

                self.heap[smallest], self.heap[i]

            )

            i = smallest


     def is_empty(self):

        return len(self.heap) == 0


class PriorityQueue:

    def __init__(self):

        self.min_heap = MinHeap()

        self.order = 0


    # Add a task with its priority

    def add_task(self, task, priority):

        self.order += 1

        # Lower priority number means higher priority.

        # Order preserves FIFO for equal priorities.

        entry = (priority, self.order, task)

        self.min_heap.insert(entry)

        print("Task added successfully.")


    # Execute the highest-priority task

    def execute_task(self):

        entry = self.min_heap.delete_min()

        if entry is None:

            print("No tasks scheduled.")

        else:

            priority, order, task = entry

            print("Executing task:", task)

            print("Priority:", priority)


    # Display pending tasks in execution order

    def display_tasks(self):

        if self.min_heap.is_empty():

            print("No tasks scheduled.")

            return

        print("\nPending Tasks (Execution Order):")

        # Sort a copy; do not modify the actual heap

        tasks = sorted(self.min_heap.heap)

        for priority, order, task in tasks:

              print("Task:", task, "| Priority:", priority)


# Menu-driven program

pq = PriorityQueue()

while True:

    print("\n--- PRIORITY QUEUE MENU ---")

    print("1. Add Task")

    print("2. Execute Highest-Priority Task")

    print("3. Display Pending Tasks")

    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        task = input("Enter task name: ")

        try:

              priority = int(input("Enter priority (1 = highest): "))

              if priority < 1:

                  print("Priority must be 1 or greater.")

              else:

                  pq.add_task(task, priority)

        except ValueError:

              print("Please enter a valid integer priority.")

    elif choice == "2":

        pq.execute_task()

    elif choice == "3":

          pq.display_tasks()

    elif choice == "4":

          print("Scheduler terminated.")

          break

    else:

          print("Invalid choice. Please try again.")









2. Theory

Heap is a complete binary tree that follows a specific ordering property.
Heap
1. Min Heap
2. Max Heap
Min Heap is a complete binary tree in which the parent node is always smaller than or equal to its child nodes.


Algorithm 1: Insert into Min Heap
Purpose: Insert a new element while maintaining the Min Heap property.
1. Start.
2. Insert the new element at the end of the heap.
3. Set i to the index of the new element.
4. While i > 0:
   - Calculate PARENT = (i - 1) // 2.
   - If HEAP[PARENT]
   
Algorithm 2: Delete Minimum Element
Purpose: Remove the smallest element from the Min Heap.
1.	Start.
2.	If the heap is empty, display “Heap is Empty” and stop.
3.	Store the root element in MIN.
4.	Remove the last element and place it at the root, if elements remain.
5.	Compare the root with its children.
6.	If the root is greater than either child, swap it with the smaller child.
7.	Repeat until the Min Heap property is restored.
8.	Return MIN.
9.	Stop.


Algorithm 3: Insert a Task into the Priority Queue
1.	Start.
2.	Accept the task name and its priority.
3.	Assign an insertion-order number to the task.
4.	Insert (priority, insertion_order, task_name) into the Min Heap.
5.	Restore the Min Heap property.
6.	Display a confirmation message.
7.	Stop.

Algorithm 4: Execute the Highest-Priority Task
1.	Start.
2.	If the priority queue is empty, display “No tasks scheduled” and stop.
3.	Remove the root element from the Min Heap.
4.	Display the task name and priority.
5.	Restore the Min Heap property.
6.	Stop.

Algorithm 5: Display Pending Tasks
1.	Start.
2.	If the priority queue is empty, display “No tasks scheduled” and stop.
3.	Display the pending tasks in ascending order of priority, preserving insertion order for ties.
4.	Stop.
