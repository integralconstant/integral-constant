def linear_search(arr, target):
    position = -1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position = i
            break
    return position

data = [10, 20, 30, 40, 50]
target_value = 50

# target_value = input("Enter the target value to search: ")
print(f"Searching for target value: {target_value}")
position = linear_search(data, target_value)
if position == -1:
    print(f"Target value {target_value} not found in the array.")
else:
    print(f"Target value {target_value} found at index {position}.")

def binary_search(arr, target):
    pos = -1
    start = 0
    end = len(arr) - 1
    while start <= end:
        mid = (start + end) // 2
        if target == arr[mid]:
            return mid
        elif target > arr[mid]:
            start = mid + 1
        else:
            end = mid - 1
    return pos

data = [10, 20, 30, 40, 50]
target1 = 0
target1 = int(input("Enter the target value to search: "))
position = binary_search(data, target1)
if position == -1:
    print(f"Target value {target1} not found in the array.")
else:
    print(f"Target value {target1} found at index {position}.")