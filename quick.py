def sort(A):
    # Do quicksort here. Use the Sorter's comparison- and swap
    # methods for automatically counting the swaps and comparisons.

    # Use A.swap(i, j) to swap the values at two indices i and j. The swap is
    # counted, when using this method. Comparisons are counted automatically.

    # velger en pivot
    def choose_pivot(A, low, high):
        mid = (low + high) // 2
        a, b, c = A[low], A[mid], A[high]

        # Returner indeksen til median(a, b, c) ved å bruke bare <
        if a < b:
            if b < c:
                return mid          # a < b < c
            elif a < c:
                return high         # a < c <= b
            else:
                return low          # c <= a < b
        else:
            if a < c:
                return low          # b <= a < c
            elif b < c:
                return high         # b < c <= a
            else:
                return mid          # c <= b <= a

    # deler opp arrayet
    def quicksort(A, low, high):
        if low >= high:
            return A
        p = partition(A, low, high)
        quicksort(A, low, p-1)
        quicksort(A, p+1, high)
        return A
    
    # partisjonerer arrayet og returnerer pivot på riktig indeks
    def partition(A, low, high):
        p = choose_pivot(A, low, high)
        A.swap(p, high)

        pivot = A[high]
        left = low
        right = high - 1

        while left <= right:
            while left <= right and A[left] < pivot:
                left += 1
            while right >= left and pivot < A[right]:
                right -= 1
            if left <= right:
                A.swap(left, right)
                left += 1
                right -= 1
        A.swap(left, high)  # flytt pivot (som ligger på high) til sin riktige plass
        return left

    # kjør quicksort på hele arrayet
    if len(A) > 1:
        quicksort(A, 0, len(A) - 1)
    return A
