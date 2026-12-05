def merge_sort(arr):
    if len(arr) > 1:

        # Divide the array into two halves
        mid = len(arr) // 2

        left = arr[:mid]
        right = arr[mid:]

        # Sort both halves
        merge_sort(left)
        merge_sort(right)

        # Merge the sorted halves
        i = j = k = 0

        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        # Copy remaining elements of left array
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy remaining elements of right array
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

    return arr


# Main program
arr = [38, 27, 43, 3, 9, 82, 10]

print("Original Array:", arr)

result = merge_sort(arr)

print("Sorted Array:", result)
