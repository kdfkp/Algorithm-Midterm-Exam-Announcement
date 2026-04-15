def bubble_sort(arr):
    n = len(arr)
    arr = arr[:]  # avoid modifying the original list
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

arr = [5, 1, 4, 2, 8]
print("Sorted Array:", bubble_sort(arr))