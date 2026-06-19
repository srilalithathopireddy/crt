def triplet_sum(arr,target):
    left=0
    right=len(arr)-1
    while left<right:
        current_sum=arr[1]+arr[left]+arr[right]
        if current_sum==target:
            return arr[1],arr[left],arr[right]
        elif current_sum<target:
            left+=1
        else:
            right-=1
    return None
arr=[1,2,3,4,5,6,8,9]
print(triplet_sum(arr,10))