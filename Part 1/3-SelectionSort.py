def selection_sort(array):
    n = len(array)
    for outer in range(n):
        smallest = outer
        for inner in range(outer + 1, n):
            array_inner = array[inner]
            array_min_index = array[smallest]
            if array[inner] < array[smallest]:
                smallest = inner
        array[outer], array[smallest] = array[smallest], array[outer]
    return array

print(selection_sort([36,63,4,94,12]))