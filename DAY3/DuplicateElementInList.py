nums=list(map(int,input("enter the list").split()))
sets=set(nums)
print(sets)
if len(nums)==len(sets):
    print("false")
else:
    print("true")