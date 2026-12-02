
# 9: Adjacency Matrix Representation of Directed and Undirected Graphs

# Aim: 
# To represent directed and undirected graphs using an adjacency matrix in Python, compute the degree (in-degree 
# and out-degree for directed graphs) of each node and check whether a specified edge is present. 


# ---------- Create Adjacency Matrix ----------

def create_matrix(n, edges, directed):

    matrix = [[0] * n for _ in range(n)]
  
    for u, v in edges:

        matrix[u][v] = 1

        if not directed:
            matrix[v][u] = 1

    return matrix


# ---------- Print Matrix ----------

def print_matrix(matrix):

    n = len(matrix)

    print(" " + " ".join(str(i) for i in range(n)))

    for i in range(n):

        print(f" {i} " + " ".join(str(x) for x in matrix[i]))


# ---------- Check Edge Present ----------

def edge_present(matrix, u, v):

    return matrix[u][v] == 1


# ---------- Main Program ----------

n = 4

edges = [(0, 1), (0, 2), (1, 2), (2, 3)]


# ----- Undirected Graph -----

print("UNDIRECTED GRAPH")

und = create_matrix(n, edges, directed=False)

print_matrix(und)

for i in range(n):

    print(f" Degree of node {i} = {sum(und[i])}")


# ----- Directed Graph -----

print("\nDIRECTED GRAPH")

dirg = create_matrix(n, edges, directed=True)

print_matrix(dirg)

for i in range(n):

    out_deg = sum(dirg[i])

    in_deg = sum(dirg[j][i] for j in range(n))

    print(f" Node {i}: In-degree = {in_deg}, Out-degree = {out_deg}")


# ----- Edge Check -----

print("\nEDGE CHECK")

for u, v in [(1, 2), (2, 1), (0, 3)]:

    print(
        f" Edge {u}->{v} in undirected graph: "
        f"{'Present' if edge_present(und, u, v) else 'Not present'}"
    )

    print(
        f" Edge {u}->{v} in directed graph : "
        f"{'Present' if edge_present(dirg, u, v) else 'Not present'}"
    )
