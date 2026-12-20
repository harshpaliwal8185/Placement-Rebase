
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


arr = [-1, 0, 1, 2, -1, -4]
n = len(arr)
x = 0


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
ans = three_sum(arr, n, x)
print(ans)