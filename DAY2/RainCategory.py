mm=int(input("enter the mm"))
if(mm<1):
    print("no rain")
elif(mm>=1 and mm<5):
    print("light rain")
elif(mm>=5 and mm<10):
    print("moderate rain")
else:
    print("heavy rain")
    