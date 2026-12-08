# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[len(arr) // 2]
#     left = [x for x in arr if x < pivot]
#     middle = [x for x in arr if x == pivot]
#     right = [x for x in arr if x > pivot]
#     return quick_sort(left) + middle + quick_sort(right)

def quick_sort2(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left, right = [], []
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
    return quick_sort2(left) + [pivot] + quick_sort2(right)

data = [188, 162, 168, 120, 50, 150, 177, 105]
# sorted_data = quick_sort(data)
# print("Sorted array using quick_sort:", sorted_data)

sorted_data2 = quick_sort2(data)
print("Sorted array using quick_sort2:", sorted_data2)