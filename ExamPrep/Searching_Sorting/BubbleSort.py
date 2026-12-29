
# Function to perform Bubble Sort
def bubble_sort(arr):

    # Find the total number of elements
    n = len(arr)

    # Outer loop controls the number of passes
    for i in range(n):

        # Initially assume no swapping is needed
        swapped = False

        # Compare adjacent elements
        # Last i elements are already sorted
        for j in range(0, n - i - 1):

            # Check whether elements are in wrong order
            if arr[j] > arr[j + 1]:

                # Swap the adjacent elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                # Mark that a swap has occurred
                swapped = True

        # If no swap happened, array is already sorted
        if not swapped:
            break

    # Return the sorted array
    return arr


# Main program
numbers = [50, 20, 40, 10, 30]

print("Original Array:", numbers)

# Call Bubble Sort function
print("Sorted Array:", bubble_sort(numbers))
