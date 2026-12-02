# 6: 8-Queens Problem using Backtracking

# Aim: 
# To implement the 8-Queens problem in Python using the Backtracking method, display a valid board 
# configuration and find the total number of solutions. 


N = 8
solutions = 0
first_solution = None


# ---------- Check Safe Position ----------

def is_safe(board, row, col):
    """Check whether a queen can be placed at board[row][col]."""

    for i in range(row):

        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False

    return True


# ---------- Solve 8-Queens Problem ----------

def solve(board, row):

    global solutions, first_solution

    if row == N:
        solutions += 1

        if first_solution is None:
            first_solution = board[:]

        return

    for col in range(N):

        if is_safe(board, row, col):

            board[row] = col

            solve(board, row + 1)

            board[row] = -1


# ---------- Main Program ----------

board = [-1] * N

solve(board, 0)


# ---------- Print First Solution ----------

print("First solution of the 8-Queens problem:")

for r in range(N):
    print(" " + " ".join(
        "Q" if first_solution[r] == c else "."
        for c in range(N)
    ))


print("Queen positions (row, column):",
      [(r + 1, first_solution[r] + 1) for r in range(N)])

print("Total number of solutions =", solutions)
