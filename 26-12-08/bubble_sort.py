def bubble_sort(arr):
    n = len(arr)
    for end in range(n-1, 0, -1):
        for cur in range(0, end):
            if arr[cur] > arr[cur+1]:
                arr[cur], arr[cur+1] = arr[cur+1], arr[cur]
    return arr

data = [188, 162, 168, 120, 50, 150, 177, 105]
sorted_data = bubble_sort(data)
print("Sorted array:", sorted_data)