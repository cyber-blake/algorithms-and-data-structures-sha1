def getMinMax(arr, n=None):
    if n is None:
        n = len(arr)
    if n == 0:
        return None
    max,min = 0,0
    if n == 1:
        max = arr[0]
        min = arr[0]
        return min, max
    if arr[0] > arr[1]:
        max = arr[0]
        min = arr[1]
    else:
        max = arr[0]
        min = arr[1]
    for i in range(2,n):
        if arr[i] > max:
            max = arr[i]
        elif arr[i] < min:
            min = arr[i]
    return min, max

