def insertion_sort(arr):
    """
    Sorts a list in ascending order using the insertion sort algorithm.
    Time Complexity: O(n^2) worst/average case, O(n) best case (already sorted)
    Space Complexity: O(1) - sorts in place
    """
    for i in range(1, len(arr)):
        key = arr[i]          # element to be inserted into the sorted part
        j = i - 1

        # Shift elements of the sorted part that are greater than key
        # one position ahead to make room for key
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Example usage
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6]
    print("Original array:", data)

    sorted_data = insertion_sort(data)
    print("Sorted array:  ", sorted_data)