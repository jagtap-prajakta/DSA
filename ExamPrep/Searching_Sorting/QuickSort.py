
# Partition function divides array around pivot
def partition(arr, low, high):

    # Select first element as pivot
    pivot = arr[low]

    # i moves from left to right
    i = low + 1

    # j moves from right to left
    j = high

    while True:

        # Find element greater than pivot
        while i <= high and arr[i] <= pivot:
            i += 1

        # Find element smaller than or equal to pivot
        while arr[j] > pivot:
            j -= 1

        # If pointers cross, stop searching
        if i >= j:
            break

        # Swap misplaced elements
        arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in its correct position
    arr[low], arr[j] = arr[j], arr[low]

    # Return pivot's final index
    return j


# Quick Sort function
def quick_sort(arr, low, high):

    # Continue if sub-array has more than one element
    if low < high:

        # Find correct pivot position
        p = partition(arr, low, high)

        # Sort elements on left side of pivot
        quick_sort(arr, low, p - 1)

        # Sort elements on right side of pivot
        quick_sort(arr, p + 1, high)


# Main program
arr = [6, 7, 70, 3, 2, 90, 45, 2]

print("Original Array:", arr)

# Call Quick Sort
quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)
