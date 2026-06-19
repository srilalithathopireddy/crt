def permute(nums,path=[]):
    if len(path)==len(nums):
        print(path)
        return
    for num in nums:
        if num not in path:
            permute(nums,path+[num])
nums=[1,2,3,4]
permute(nums)
