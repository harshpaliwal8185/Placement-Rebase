arr = [1, 2, 4, 6, 8, 9, 14, 15]
n = len(arr)
x = 13

def two_pointer(arr, n, x):
    left =0 
    right = n-1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == x:
            return [left,right]
        elif current_sum > x:
            right -= 1
        else: left += 1
    return False

ans = two_pointer(arr, n, x)
print(ans)