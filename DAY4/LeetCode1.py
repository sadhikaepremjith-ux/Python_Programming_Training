nums={3,2,4}    #optimal code
target=6
d={}
for i,num in enumerate(nums):
    compliment=target-num
    if compliment in d:
        print(d[compliment]," ",i)
    d[num]=i