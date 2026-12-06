import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    n = len(A)
    m = len(A[0])
    B = np.zeros((m,n))
    for i in range(0,n):
        for j in range(0,m):
            B[j][i] = A[i][j]
    return B
