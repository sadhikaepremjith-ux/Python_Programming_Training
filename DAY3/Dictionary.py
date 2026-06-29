numbers=list(map(int,input("Enter the value").split()))
k=int(input("Enter the threshold value"))
freq=dict()
for num in numbers:    #initialising the dictionary
    freq[num]=freq.get(num,0)+1
for num, count in freq.items():  #num is the key and count is the value(no of occurences)
    if count>k:
        print(f"{num}:{count} times")
    