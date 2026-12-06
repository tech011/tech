
# Max Heap and Priority Queue for Task Scheduling

class MaxHeap:

     def __init__(self):

           self.heap = []


     # Insert an element into the Max Heap

     def insert(self, item):

        self.heap.append(item)

        i = len(self.heap) - 1

        # Heapify-up

        while i > 0:

            parent = (i - 1) // 2

            if self.heap[parent] >= self.heap[i]:

                break

            self.heap[parent], self.heap[i] = (

                self.heap[i], self.heap[parent]

            )

            i = parent


     # Remove and return the maximum element

     def delete_max(self):

        if len(self.heap) == 0:

            return None

        maximum = self.heap[0]

        last = self.heap.pop()

        if len(self.heap) > 0:

            self.heap[0] = last

            self.heapify_down(0)

        return maximum


     # Restore Max Heap property downward

     def heapify_down(self, i):

        size = len(self.heap)

        while True:

            largest = i

            left = 2 * i + 1

            right = 2 * i + 2

            if (left < size and

                      self.heap[left] > self.heap[largest]):

                largest = left

            if (right < size and

                      self.heap[right] > self.heap[largest]):

                largest = right

            if largest == i:

                break

            self.heap[i], self.heap[largest] = (

                self.heap[largest], self.heap[i]

            )

            i = largest


     def is_empty(self):

        return len(self.heap) == 0


class PriorityQueue:

    def __init__(self):

        self.max_heap = MaxHeap()

        self.order = 0


    # Add a task with its priority

    def add_task(self, task, priority):

        self.order += 1

        # Higher priority number means higher priority.

        # Order preserves FIFO for equal priorities.

        entry = (priority, -self.order, task)

        self.max_heap.insert(entry)

        print("Task added successfully.")


    # Execute the highest-priority task

    def execute_task(self):

        entry = self.max_heap.delete_max()

        if entry is None:

            print("No tasks scheduled.")

        else:

            priority, order, task = entry

            print("Executing task:", task)

            print("Priority:", priority)


    # Display pending tasks in execution order

    def display_tasks(self):

        if self.max_heap.is_empty():

            print("No tasks scheduled.")

            return

        # Sort a copy; do not modify the actual heap

        tasks = sorted(self.max_heap.heap, reverse=True)

        print("\nPending Tasks (Execution Order):")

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

              priority = int(input("Enter priority (5 = highest): "))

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
