n=input()
increasing=True
decreasing=True
length=len(n)
for i in range(length-1):
    if int(n[i+1])!=int(n[i])+1:
        increasing=False
    if int(n[i+1])!=int(n[i])-1:
        decreasing=False
if increasing:
    print("incrasing fancy num")
elif decreasing:
    print("decreasing fancy num")
else:
    print("not fancy num")    
