n=[int(input()) for i in range(n)]
even=int(input())%2
odd=even+1

for num in n:
    if(odd==0):
        print("odd")
    else:
        print("even")
    