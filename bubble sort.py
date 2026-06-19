def BubbleSort(nums):
    L=len(nums)
    c=0
    for j in range(L):
        for i in range(L-1):
            if nums[i]>nums[i+1]:
                c+=1
                nums[i],nums[i+1] = nums[i+1],nums[i]
                swapped=True
            print(c,j,i,nums)
        if not swapped:
            break
    return nums

nums = [5,4,3,2,1]
print(BubbleSort(nums))