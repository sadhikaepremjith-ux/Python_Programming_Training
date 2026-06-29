# Third Mx Using Binary Search
def thirdMax(nums):
    unique=set(nums)
    unique=sorted(unique,reverse=True)
    
    #return 3rd element
    #[1,2,3] the 3rd largest is 1
    if len(unique)>=3:
        return unique[2]
    return unique[0]
#main
nums=list(map(int,input("Enter numbers:").split()))
print(thirdMax(nums))