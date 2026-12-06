# 9 – Dijkstra's Shortest Path Algorithm Using Adjacency Matrix
# 1. Aim - To implement Dijkstra’s Algorithm in Python to find the shortest paths from a given source vertex to 
# all other vertices in a weighted graph using an adjacency matrix.




INF = float('inf')
n = 0
graph = []

def create_graph():
  global n, graph
  n = int(input("Enter number of vertices: "))
  graph = [[INF for j in range(n)] for i in range(n)]

  for i in range(n):
     graph[i][i] = 0

  e = int(input("Enter number of edges: "))
  print("Enter edge details (source destination weight)")
  print("Vertices should be numbered from 0 to", n - 1)

  for i in range(e):
     u, v, w = map(int, input("Enter edge: ").split())

     if 0 <= u < n and 0 <= v < n and w >= 0:
        graph[u][v] = w
        graph[v][u] = w
     else:
        print("Invalid edge or negative weight!")

  print("Weighted graph created successfully.")


def display_graph():
  if n == 0:
     print("Create the graph first.")
     return

  print("\nWeighted Adjacency Matrix:")

  for row in graph:
     for value in row:
       if value == INF:
          print("INF", end="\t")
       else:
          print(value, end="\t")
     print()


def dijkstra(source):
  if source < 0 or source >= n:
     print("Invalid source vertex.")
     return

  distance = [INF] * n
  visited = [False] * n
  parent = [-1] * n

  distance[source] = 0

  for i in range(n):
     # Find the unvisited vertex with minimum distance
     min_distance = INF
     current = -1

     for j in range(n):
       if not visited[j] and distance[j] < min_distance:
          min_distance = distance[j]
          current = j

     # Stop if remaining vertices are unreachable
     if current == -1:
       break

     visited[current] = True

     # Update distances of adjacent vertices
     for neighbor in range(n):
       if (not visited[neighbor]
                and graph[current][neighbor] != INF):

            new_distance = (
                distance[current] + graph[current][neighbor]
            )

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                parent[neighbor] = current

  print("\nShortest Paths from Source Vertex:", source)
  print("--------------------------------------")

  for vertex in range(n):
    if distance[vertex] == INF:
       print("Vertex", vertex, ": Not reachable")
    else:
       path = []
       temp = vertex

       while temp != -1:
            path.append(temp)
            temp = parent[temp]

       path.reverse()

       print("Vertex:", vertex)
       print("Shortest Distance:", distance[vertex])
       print("Shortest Path:", " -> ".join(map(str, path)))
       print("--------------------------------------")


# Main Menu
while True:
  print("\n--- DIJKSTRA'S ALGORITHM ---")
  print("1. Create Weighted Graph")
  print("2. Display Adjacency Matrix")
  print("3. Find Shortest Paths")
  print("4. Exit")

  choice = int(input("Enter your choice: "))

  if choice == 1:
    create_graph()

  elif choice == 2:
    display_graph()

  elif choice == 3:
    if n == 0:
          print("Create the graph first.")
    else:
          source = int(input("Enter source vertex: "))
          dijkstra(source)

  elif choice == 4:
    print("Program terminated.")
    break

  else:
    print("Invalid choice!")










Algorithm 1: Create a Weighted Graph Using Adjacency Matrix
1. Start.
2. Accept the number of vertices n.
3. Create an n × n adjacency matrix initialized with infinity (INF).
4. Set all diagonal elements to 0.
5. Accept the number of edges.
6. For each edge, accept the source vertex, destination vertex, and weight.
7. Store the weight in the corresponding matrix position.
8. For an undirected graph, store the weight in both directions.
9. Stop.


Algorithm 2: Dijkstra's Shortest Path Algorithm
1. Start.
2. Accept the source vertex.
3. Initialize the distance array:
   - Set the source vertex distance to 0.
   - Set all other vertex distances to infinity.
4. Initialize all vertices as unvisited.
5. Repeat the following steps until all reachable vertices are processed:
   - Find the unvisited vertex having the minimum distance.
   - Mark that vertex as visited.
   - Check all its adjacent vertices.
   - For each unvisited adjacent vertex:
     - Calculate the new distance using:
\[
new\_distance =
distance[current] + weight[current][neighbor]
\]

- If the new distance is smaller than the existing distance, update the distance.
- Update the predecessor of that vertex.
6. Display the shortest distance from the source to every vertex.
7. Display the shortest path to each reachable vertex using the predecessor array.
8. Stop.