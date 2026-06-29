n=int(input())
s=n*n
dig=len(str(n))
right=s%(10**dig)
left=s//(10**dig)
if left+right==n:
    print("kepre")
else:
    print("not kepre")