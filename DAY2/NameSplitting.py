name=input("Enter the string")
mid=len(name)//2
firstPart=name[:mid]
secPart=name[mid:]
RevfirstPart=firstPart[::-1]
RevsecPart=secPart[::-1]
result=RevsecPart+RevfirstPart
print(result)

