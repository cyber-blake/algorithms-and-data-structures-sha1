def selection_sort(array):
    n = len(array)
    for outer in range(n):
        min_index = outer
        for inner in range(outer + 1, n):
            x = array[inner]
            y = array[min_index]
            if array[inner] < array[min_index]:
                min_index = inner
        array[outer], array[min_index] = array[min_index], array[outer]
    return array

print(selection_sort([36,63,4,94,12]))