def insertionSort(arr):
    n = len(arr)
    
    if n <= 1:
        return
    for outer in range(1, n):
        key = arr[outer]         
        inner = outer - 1
        while inner >= 0 and key < arr[inner]: 
            arr[inner + 1] = arr[inner]
            inner -= 1
        arr[inner + 1] = key      


arr = [36,63,4,94,12]
insertionSort(arr)
print(arr)