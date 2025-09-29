def sort(A):
    n = int(len(A))

    for i in range(n - 2):
        for j in range(n - i - 2):
            if A[j] > A[j + 1]:
                A.swap(j, j + 1)
    
    return A