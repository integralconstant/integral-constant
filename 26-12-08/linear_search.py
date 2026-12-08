def linear_search(arr, target):
    position = -1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position = i
            break
    return position

data = [10, 20, 30, 40, 50]
target_value = 0

target_value = input("Enter the target value to search: ")
print(f"Searching for target value: {target_value}")
position = linear_search(data, target_value)
if position == -1:
    print(f"Target value {target_value} not found in the array.")
else:
    print(f"Target value {target_value} found at index {position}.")