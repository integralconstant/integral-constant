# def find_min(arr):
#     min_idx = 0
#     after_arr = []
#     for i in range(1, len(arr)):
#         min_idx = 0
#         for j in range(1, len(arr)):
#             if arr[j] < arr[min_idx]:
#                 min_idx = j
#         after_arr.append(arr[min_idx])
#         arr[min_idx] = float('inf')  # Mark the minimum element as "used"
#     return after_arr

# test_arr = [1, 3, 5, 7, 0, 2, 4, 8, 8, 1]


# foo_index = find_min(test_arr)
# print("Sorted array:", foo_index)

def selection_sort(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_idx = i
        for j in range(i+1, n):
            if (arr[min_idx] > arr[j]):
                min_idx = j
        temp = arr[i]
        arr[i] = arr[min_idx]
        arr[min_idx] = temp
        
    return arr

test_arr = [1, 3, 5, 7, 0, 2, 4, 8, 8, 1]
sorted_arr = selection_sort(test_arr)
print("Sorted array:", sorted_arr)