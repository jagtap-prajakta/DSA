
# Function to perform Binary Search
def binary_search(arr, target):

    # low represents the starting index
    low = 0

    # high represents the last index
    high = len(arr) - 1

    # Continue searching while valid elements remain
    while low <= high:

        # Calculate the middle index
        mid = (low + high) // 2

        # Check if middle element is the target
        if arr[mid] == target:

            # Return the index if element is found
            return mid

        # If target is greater than middle element
        elif arr[mid] < target:

            # Ignore the left half
            low = mid + 1

        # If target is smaller than middle element
        else:

            # Ignore the right half
            high = mid - 1

    # Return -1 if target is not present
    return -1


# Main program
numbers = [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]

# Search for 59
print(binary_search(numbers, 59))
