# Function to perform Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    # Select the last element as pivot
    pivot = arr[-1]

    # Divide elements into two lists
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    # Recursively sort both lists
    return quick_sort(left) + [pivot] + quick_sort(right)


# Function to display the array
def display(arr):
    print("Sorted Array:", arr)


# Main function
def main():
    arr = [45, 12, 89, 33, 7, 56, 21]

    print("Original Array:", arr)

    sorted_arr = quick_sort(arr)

    display(sorted_arr)


# Function call
main()
