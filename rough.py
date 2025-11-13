nums = [2,3,3,4,4,5]
val = 4
k = 0

k=0
for r in range(len(nums)):
    if nums[r] != val:
        nums[k] = nums[r]
        k+=1

for j in range(k, len(nums)):
    nums[j] = "_"

print(k, nums)

