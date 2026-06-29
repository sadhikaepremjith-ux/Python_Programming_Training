a=int(input())
b=int(input())
c=int(input())
if(a>=b and a<=c) or (a<=b and a>=c):
    print("a is 2nd largest")
elif(b>=a and b<=c) or (b<=a and b>=c):
    print("b is 2nd largest")
else:
    print("c is 2nd largest")