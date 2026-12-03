def insertion_sort(arr, data):
    find_idx = -1
    for i in range(0, len(arr)):
        if (arr[i] > data):
            find_idx = i
            break
    if find_idx == -1:
        return len(arr)
    else:
        return find_idx
    
before = [108, 302, 49, 103, 83, 405]
after = []

print('Before sorting:', before)
for i in range(len(before)):
    data = before[i]
    insPos = insertion_sort(after, data)
    after.insert(insPos, data)
print('After sorting:', after)
    
test_arr = []
insPos = insertion_sort(test_arr, 55)
print('Insertion position-->', insPos)

test_arr = [33, 77, 88]
insPos = insertion_sort(test_arr, 55)
print('Insertion position-->', insPos)

test_arr = [33, 55, 77, 88]
insPos = insertion_sort(test_arr, 100)
print('Insertion position-->', insPos)

def efficient_insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        for j in range(i, 0, -1):
            if (arr[j-1] > arr[j]):
                arr[j-1], arr[j] = arr[j], arr[j-1]
    return arr

test_arr = [203, 9012, 94, 11, 39, 59, 586, 9328, 430, 234, 9230]
sorted_arr = efficient_insertion_sort(test_arr)
print('Sorted array:', sorted_arr)