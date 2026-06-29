day=input().strip()

#strip func removes leading and trailing spaces
attendees=int(input("Enter The Attendees"))

#Function In Python
def classifySuccessOfParty(day,attendees):
    weekdays=["MON","TUE","WED","THUR"]
    weekends=["FRI","SAT","SUN"]
    if day not in weekdays and day not in weekends:
        return "INVALID DAY"
    if attendees<0:
        return "INVALID ATTENDEES"
    if day in weekdays:
        if 700<=attendees<=1000:
            return "Successfull"
        else:
            return "Unsuccessfull"
    if day in weekends:
        if attendees>=1500:
            return "Successfull"
        else:
            return "Unsuccessfull"    
result = classifySuccessOfParty(day, attendees)
print(result)        
    