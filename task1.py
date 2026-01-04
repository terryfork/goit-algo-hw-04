import random
import timeit

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    # Спочатку об'єднайте менші елементи
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Якщо в лівій або правій половині залишилися елементи, 
    # додайте їх до результату
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst


def make_test_list(count):
    return [random.randint(0, 100*count) for i in range(count)]

def main():
    n = 1000
    test_list1 = make_test_list(100)
    test_list2 = make_test_list(1000)
    test_list3 = make_test_list(10000)

    print("Сортування 100 елементів:")
    print("insertion sort:\t", timeit.timeit(lambda: insertion_sort(test_list1), number=n))
    print("merge sort:\t", timeit.timeit(lambda: merge_sort(test_list1), number=n))
    print("tim sort:\t", timeit.timeit(lambda: sorted(test_list1), number=n))

    print("Сортування 1000 елементів:")
    print("insertion sort:\t", timeit.timeit(lambda: insertion_sort(test_list2), number=n))
    print("merge sort:\t", timeit.timeit(lambda: merge_sort(test_list2), number=n))
    print("tim sort:\t", timeit.timeit(lambda: sorted(test_list2), number=n))

    print("Сортування 10000 елементів:")
    print("insertion sort:\t", timeit.timeit(lambda: insertion_sort(test_list3), number=n))
    print("merge sort:\t", timeit.timeit(lambda: merge_sort(test_list3), number=n))
    print("tim sort:\t", timeit.timeit(lambda: sorted(test_list3), number=n))


if __name__ == "__main__":
    main()

