
array = [36, 63, 4, 94, 12, 35, 3, 27, 11, 28]
array_length = len(array)

for outer in range(array_length-1):
    for inner in range(array_length - outer - 1):
        x = array[inner] # для наглядности 
        y = array[inner + 1] # для наглядности 
        if array[inner] > array[inner + 1]:
            array[inner], array[inner + 1] = array[inner + 1], array[inner]

print(array)