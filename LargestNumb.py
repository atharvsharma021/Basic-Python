def largest_element(arr):
    largest = arr[0]
    for num in arr:
        if num > largest:
            largest = num
    return largest


my_array = [1, 2, 3, 4, 5, 0, 95, 2, 103, 5]
result = largest_element(my_array)
print(result)
