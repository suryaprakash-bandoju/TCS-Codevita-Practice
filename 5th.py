nums = [1, 2, 3, 4]
n    = len(nums)
L    = [1] * n
for i in range(1, n):
    L[i] = L[i-1] * nums[i-1]
R = [1] * n
for i in range(n-2, -1, -1):
    R[i] = R[i+1] * nums[i+1]
ans = [1] * n
for i in range(n):
    ans[i] = L[i] * R[i]
print(ans)