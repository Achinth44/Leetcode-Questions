#Ottakk cheythatha mone

nums = [2,3,3,4,4,4,5,6,7,8,8,9]
k = 0

for i in range(len(nums)-1):
    if nums[i] != nums[i+1]:
        k+=1
        nums[k]=nums[i+1]

for j in range(len(nums)-1, k, -1 ):
    nums[j] = "_"
       
print(nums)
