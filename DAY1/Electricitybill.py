n=int(input())
s=1
p=1
if (n<=100 and n>0):
    s=n*1.50
elif(100<n<200):
    p=(s +(n-100)*2.50)
else:
    
    q=(s+p+(n-200))*4
    print(q)