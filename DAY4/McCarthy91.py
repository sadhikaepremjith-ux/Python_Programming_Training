def mcCarthy(n):
    if n>100:
        return n-10 #base case
    return mcCarthy(mcCarthy(n+11))  #recursive case
#Driver Code
n=int(input("enter the number:"))
print("Number:",mcCarthy(n))