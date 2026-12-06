# 8 – Graph Representation Using Adjacency List and BFS/DFS Traversals
# Aim: To Represent a graph using adjacency list and perform BFS and DFS traversals.


# Graph Representation and Traversal using BFS and DFS

from collections import deque

# Graph using Adjacency List
graph = {}

# Add a vertex
def add_vertex(vertex):
  if vertex not in graph:
    graph[vertex] = []

# Add an edge (Undirected Graph)
def add_edge(u, v):
  add_vertex(u)
  add_vertex(v)
  graph[u].append(v)
  graph[v].append(u)

# Display Adjacency List
def display_graph():
  if not graph:
    print("Graph is Empty")
    return

  print("\nAdjacency List:")
  for vertex in graph:
    print(vertex, "->", graph[vertex])

# Breadth-First Search (BFS)
def bfs(start):
  if start not in graph:
     print("Starting vertex not found.")
     return

  visited = set()
  queue = deque()

  visited.add(start)
  queue.append(start)

  print("BFS Traversal:", end=" ")

  while queue:
     vertex = queue.popleft()
     print(vertex, end=" ")

     for neighbour in graph[vertex]:
        if neighbour not in visited:
            visited.add(neighbour)
            queue.append(neighbour)

  print()

# Depth-First Search (DFS)
def dfs_util(vertex, visited):
  visited.add(vertex)
  print(vertex, end=" ")

  for neighbour in graph[vertex]:
     if neighbour not in visited:
        dfs_util(neighbour, visited)

def dfs(start):
  if start not in graph:
    print("Starting vertex not found.")
    return

  visited = set()
  print("DFS Traversal:", end=" ")
  dfs_util(start, visited)
  print()

# Menu-driven program
while True:
  print("\n--- GRAPH MENU ---")
  print("1. Add Vertex")
  print("2. Add Edge")
  print("3. Display Adjacency List")
  print("4. BFS Traversal")
  print("5. DFS Traversal")
  print("6. Exit")

  choice = input("Enter your choice: ")

  if choice == "1":
    vertex = input("Enter vertex: ")
    add_vertex(vertex)
    print("Vertex added successfully.")

  elif choice == "2":
    u = input("Enter first vertex: ")
    v = input("Enter second vertex: ")
    add_edge(u, v)
    print("Edge added successfully.")

  elif choice == "3":
    display_graph()

  elif choice == "4":
    start = input("Enter starting vertex: ")
    bfs(start)

  elif choice == "5":
    start = input("Enter starting vertex: ")
    dfs(start)

  elif choice == "6":
    print("Program terminated.")
    break

  else:
    print("Invalid choice. Please try again.")









Algorithm 1: Create Graph Using Adjacency List
Purpose: Represent a graph using an adjacency list.
1. Start.
2. Create an empty adjacency list.
3. Accept the number of vertices and edges.
4. Repeat for each edge:
   - Accept two vertices U and V.
   - Add V to the adjacency list of U.
   - Add U to the adjacency list of V (for an undirected graph).
5. Display the adjacency list.
6. Stop.


Algorithm 2: Breadth-First Search (BFS)
Purpose: Traverse the graph level by level using a queue.
1. Start.
2. Create an empty queue and a visited set.
3. Mark the starting vertex as visited.
4. Insert the starting vertex into the queue.
5. Repeat while the queue is not empty:
   - Remove the front vertex from the queue.
   - Display the removed vertex.
   - Visit all its adjacent vertices.
   - If an adjacent vertex is not visited:
     - Mark it as visited.
     - Insert it into the queue.
6. Stop.


Algorithm 3: Depth-First Search (DFS)
Purpose: Traverse the graph by exploring as deeply as possible before backtracking.
1. Start.
2. Create an empty visited set.
3. Call the DFS function with the starting vertex.
4. If the current vertex is not visited:
   - Mark it as visited.
   - Display the current vertex.
   - Visit each adjacent vertex that has not been visited by recursively calling DFS.
5. Stop.