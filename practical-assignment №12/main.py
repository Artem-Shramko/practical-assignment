                                      #Task 12.1
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


numbers = [64,34,25,12,22,11,90]

print("Відсортований масив:", bubble_sort(numbers))
                                    #Task 12.2
def counting_sort(arr):
    if not arr:
        return arr

    max_value = max(arr)
    count = [0] * (max_value + 1)

    for num in arr:
        count[num] += 1

    result = []

    for i in range(len(count)):
        result.extend([i] * count[i])

    return result


numbers = [4, 2, 2, 8, 3, 3, 1]

print("Відсортований масив:", counting_sort(numbers))
