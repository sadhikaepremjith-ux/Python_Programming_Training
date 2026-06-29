n=int(input())
for i in range(1,2*n):
    for i in range(1,n+1):
        print("*" *i + " " *2*(n-i))
    for i in range(n,0,-1):
        print("*" *i + " " *2*(n-i))