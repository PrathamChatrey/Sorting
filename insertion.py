# Function to perform Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Shift elements greater than key
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1

        # Insert key at correct position
        arr[j + 1] = key

    return arr


# Function to display array
def display(arr):
    print("Sorted Array:", arr)


# Main function
def main():
    arr = [45, 12, 89, 33, 7, 56, 21]

    print("Original Array:", arr)

    insertion_sort(arr)

    display(arr)


# Function call
main()
