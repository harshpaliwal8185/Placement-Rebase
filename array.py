
def two_pointer(arr, n, x):
    left = 0
    right = n-1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == x:
            return [left,right]
        elif current_sum > x:
            right -= 1
        else: left += 1
    return [-1, -1] 


def three_sum(arr, n, x):
    arr.sort()
    ans = []
    for i in range(n-2):
        if i > 0 and arr[i] == arr[i-1]:
            continue
        left = i + 1
        right = n - 1
        while left < right:
            current_sum = arr[i] + arr[left] + arr[right]
            if current_sum == x:
                ans.append([arr[i], arr[left], arr[right]])
                left += 1
                right -= 1
            elif current_sum > x:
                right -= 1
            else:
                left += 1
    return ans if ans else [-1,-1,-1]
# ans = three_sum(arr, n, x)
# print(ans)


# moves all zeroes to the end of the array 
# while maintaining the relative order of the non-zero elements.

def move_zero(arr):
    n = len(arr)
    left = 0

    for right in range(n):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
    return arr

arr = [0, 1, 0, 3, 12]
result = move_zero(arr)
print(result)