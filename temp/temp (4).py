# 4: Strassen's Matrix Multiplication (Divide and Conquer)


# Aim: 
# To implement Strassen's matrix multiplication algorithm in Python using the Divide and Conquer method and to 
# verify the product of two square matrices.


# ---------- Matrix Addition ----------

def add(A, B):
    n = len(A)
    return [
        [A[i][j] + B[i][j] for j in range(n)]
        for i in range(n)
    ]


# ---------- Matrix Subtraction ----------

def sub(A, B):
    n = len(A)
    return [
        [A[i][j] - B[i][j] for j in range(n)]
        for i in range(n)
    ]


# ---------- Split Matrix ----------

def split(M):
    """Split matrix M into four equal quadrants."""

    n = len(M) // 2

    A11 = [row[:n] for row in M[:n]]
    A12 = [row[n:] for row in M[:n]]

    A21 = [row[:n] for row in M[n:]]
    A22 = [row[n:] for row in M[n:]]

    return A11, A12, A21, A22


# ---------- Strassen Algorithm ----------

def strassen(A, B):
    """Multiply square matrices A and B (size a power of 2)."""

    n = len(A)

    # Base Case
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    # Split matrices into four parts
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    # Seven recursive multiplications
    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, sub(B12, B22))
    M4 = strassen(A22, sub(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(sub(A21, A11), add(B11, B12))
    M7 = strassen(sub(A12, A22), add(B21, B22))

    # Calculate four result quadrants
    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)

    # Combine four quadrants
    half = n // 2
    C = [[0] * n for _ in range(n)]

    for i in range(half):
        for j in range(half):
            C[i][j] = C11[i][j]
            C[i][j + half] = C12[i][j]
            C[i + half][j] = C21[i][j]
            C[i + half][j + half] = C22[i][j]

    return C


# ---------- Print Matrix ----------

def print_matrix(name, M):
    print(name)
    for row in M:
        print(" ", row)


# ---------- Main Program ----------

A = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

B = [
    [1, 0, 2, 1],
    [0, 1, 0, 2],
    [3, 1, 1, 0],
    [1, 2, 0, 1]
]

print_matrix("Matrix A:", A)
print_matrix("Matrix B:", B)

C = strassen(A, B)

print_matrix("Product C = A x B (Strassen):", C)