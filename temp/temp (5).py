# 5: 0/1 Knapsack (Dynamic Programming) and Graph Coloring (Backtracking)

# Aim: 
# To implement (i) the 0/1 Knapsack problem using Dynamic Programming and (ii) the m-Coloring problem of a 
# graph using Backtracking in Python. 



# ---------- Part A: 0/1 Knapsack ----------

def knapsack(W, wt, val, n):
    """Return maximum value and selected items for capacity W."""

    K = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, W + 1):

            if wt[i - 1] <= w:
                K[i][w] = max(
                    val[i - 1] + K[i - 1][w - wt[i - 1]],
                    K[i - 1][w]
                )

            else:
                K[i][w] = K[i - 1][w]

    # Trace back the selected items
    items, w = [], W

    for i in range(n, 0, -1):
        if K[i][w] != K[i - 1][w]:
            items.append(i)
            w -= wt[i - 1]

    return K[n][W], sorted(items)


# ---------- Part B: Graph Coloring ----------

def is_safe(v, graph, color, c):

    for u in range(len(graph)):
        if graph[v][u] == 1 and color[u] == c:
            return False

    return True


def graph_coloring(graph, m, color, v):

    if v == len(graph):
        return True

    for c in range(1, m + 1):

        if is_safe(v, graph, color, c):

            color[v] = c

            if graph_coloring(graph, m, color, v + 1):
                return True

            color[v] = 0

    return False


# ---------- Main Program ----------

print("---- 0/1 Knapsack Problem ----")

val = [60, 100, 120]
wt = [10, 20, 30]
W = 50

print("Values :", val)
print("Weights :", wt)
print("Capacity:", W)

best, chosen = knapsack(W, wt, val, len(val))

print("Maximum value =", best)
print("Items selected (1-based):", chosen)


print("\n---- Graph Coloring Problem ----")

graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m = 3
color = [0] * len(graph)

if graph_coloring(graph, m, color, 0):

    print(f"Graph can be colored with {m} colors:")

    for v, c in enumerate(color):
        print(f" Vertex {v} -> Color {c}")

else:
    print(f"Graph cannot be colored with {m} colors")