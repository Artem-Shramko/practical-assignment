                                     #Task 13.1
def binary_search(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    data = [3, 7, 12, 18, 24, 31, 45, 59]
    print(binary_search(data, 18))
    print(binary_search(data, 20))
                                    #Task 13.2
    def lower_bound(arr: list[int], target: int) -> int:
        low = 0
        high = len(arr)

        while low < high:
            mid = low + (high - low) // 2
            if arr[mid] >= target:
                high = mid
            else:
                low = mid + 1

        return low


    def upper_bound(arr: list[int], target: int) -> int:
        low = 0
        high = len(arr)

        while low < high:
            mid = low + (high - low) // 2
            if arr[mid] > target:
                high = mid
            else:
                low = mid + 1

        return low


    def count_occurrences(arr: list[int], target: int) -> int:
        return upper_bound(arr, target) - lower_bound(arr, target)


    if __name__ == "__main__":
        data = [1, 2, 4, 4, 4, 5, 6, 8, 9]
        print(count_occurrences(data, 4))
        print(count_occurrences(data, 7))
