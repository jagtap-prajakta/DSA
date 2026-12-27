
# Function to merge two sorted lists
def merge(left, right):

    # Create an empty list for sorted elements
    sorted_list = []

    # i tracks elements in left list
    # j tracks elements in right list
    i = j = 0

    # Compare elements until one list becomes empty
    while i < len(left) and j < len(right):

        # If left element is smaller or equal
        if left[i] <= right[j]:

            # Add left element to sorted list
            sorted_list.append(left[i])

            # Move to next left element
            i += 1

        else:

            # Add right element to sorted list
            sorted_list.append(right[j])

            # Move to next right element
            j += 1

    # Add remaining elements from left list
    sorted_list.extend(left[i:])

    # Add remaining elements from right list
    sorted_list.extend(right[j:])

    # Return merged sorted list
    return sorted_list


# Function to divide and sort the list
def merge_sort(arr):

    # Base case: 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Find the middle index
    mid = len(arr) // 2

    # Divide array into two halves
    left_half = merge_sort(arr[:mid])

    right_half = merge_sort(arr[mid:])

    # Merge the two sorted halves
    return merge(left_half, right_half)


# Main program
numbers = [38, 27, 43, 3, 9, 82, 10]

# Call Merge Sort and display result
print("Sorted array:", merge_sort(numbers))
