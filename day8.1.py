#array rotations:
def left_rotate(arr,k):
    n=len(arr)
    k=k%n #important for larger k
    temp=arr[:k]
    arr=arr[k:]+temp
    return arr
arr=[1,2,3,4,5]
print(left_rotate(arr,7))
