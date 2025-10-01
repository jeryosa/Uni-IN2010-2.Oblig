import random

#så lengde arrayet ikke er sortert, så shuffle arrayet fram til det er riktig sortert. veldig dårlig men morsom algoritme. beste tilfelle O(1), verste tilfelle O(evig)
def sort(A):
    def bogosort(A):
        while not is_sorted(A):
            random.shuffle(A)
        return A

    def is_sorted(A):
        return all(A[i] <= A[i+1] for i in range(len(A)-1))

    return bogosort(A)

