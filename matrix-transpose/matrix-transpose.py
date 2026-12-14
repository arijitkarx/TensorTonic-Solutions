import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    n,m = len(A),len(A[0])
    ans=np.zeros((m,n))
    for i in range(n):
        for j in range(m): 
            ans[j][i]=A[i][j]
    return ans
            
            
